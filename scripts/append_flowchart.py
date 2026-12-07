import json
import re
from pathlib import Path
import pandas as pd

DATA_URL = "https://epoch.ai/data/all_ai_models.csv"
README_PATH = Path("README.md")
STATE_PATH = Path("state.json")
COMPANIES_DIR = Path("companies")
START_DATE = "2026-01-01"

COUNTRY_MAP = {
    "United States of America": "USA",
    "United Kingdom of Great Britain and Northern Ireland": "UK",
    "United Kingdom": "UK",
}


def clean_text(text, max_len: int = 45) -> str:
    if pd.isna(text):
        return "N/A"
    s = COUNTRY_MAP.get(str(text).strip(), str(text).strip())
    cleaned = re.sub(r'["`\[\]\(\)\{\}<>|]', "", s).strip()
    return (cleaned[: max_len - 3] + "...") if len(cleaned) > max_len else cleaned


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return slug or "unknown"


def is_top_model(row) -> bool:
    frontier = str(row.get("Frontier model", "")).strip().lower() in {"true", "yes", "1"}
    notable = pd.notna(row.get("Notability criteria")) and str(row.get("Notability criteria")).strip() != ""
    return frontier or notable


def ensure_company_file(filepath: Path, company: str) -> str:
    if filepath.exists():
        return filepath.read_text(encoding="utf-8")
    template = (
        f"[← Back to Global Dashboard](../README.md)\n\n"
        f"# {company} — AI Models\n\n"
        f"## Release Timeline\n\n"
        f"```mermaid\n"
        f"flowchart TD\n"
        f'    START(["{clean_text(company, 35)} Timeline"])\n'
        f"    %% APPEND_HERE\n"
        f"```\n\n"
        f"## Model List\n\n"
        f"| Release Date | Model | Domain | Accessibility | Top Model? |\n"
        f"| :--- | :--- | :--- | :--- | :--- |\n"
        f"<!-- APPEND_ROW -->\n"
    )
    filepath.write_text(template, encoding="utf-8")
    return template


def main() -> None:
    COMPANIES_DIR.mkdir(exist_ok=True)
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))

    counter = state.get("counter", 0)
    top_last_node = state.get("top_last_node", "TOP_START")
    company_last_node = state.get("company_last_node", {})
    seen_models = set(state.get("seen_models", []))
    seen_top = set(state.get("seen_top_models", []))
    company_stats = state.get("company_stats", {})

    df = pd.read_csv(DATA_URL)
    df["Publication date"] = pd.to_datetime(df["Publication date"], errors="coerce")
    df = df.dropna(subset=["Model", "Publication date"])
    df = df[df["Publication date"] >= START_DATE].sort_values(
        by=["Publication date", "Model"], ascending=True
    )

    top_mermaid_lines = []
    top_table_rows = []
    company_updates = {}

    for _, row in df.iterrows():
        pub_date = row["Publication date"].strftime("%Y-%m-%d")
        model_name = clean_text(row["Model"])
        raw_org = "Unknown" if pd.isna(row.get("Organization")) else str(row["Organization"]).split(",")[0].strip()
        company = clean_text(raw_org, 40)
        slug = slugify(company)
        country = clean_text(row.get("Country (of organization)", "Global"), 20)
        domain = clean_text(row.get("Domain", "General"), 30)
        access = clean_text(row.get("Model accessibility", "N/A"), 25)
        top_flag = is_top_model(row)

        unique_key = f"{pub_date}::{company}::{model_name}"
        if unique_key in seen_models:
            continue

        counter += 1
        node_id = f"M{counter:04d}"

        # 1. Queue append-only update for the company's dedicated page
        last_c_node = company_last_node.get(slug, "START")
        c_label = f"{pub_date} | {model_name}<br/>{domain}"
        company_updates.setdefault(slug, {"name": company, "mermaid": [], "rows": []})
        company_updates[slug]["mermaid"].append(f'    {node_id}["{c_label}"]')
        company_updates[slug]["mermaid"].append(f"    {last_c_node} --> {node_id}")
        badge = "Yes" if top_flag else "-"
        company_updates[slug]["rows"].append(
            f"| {pub_date} | **{model_name}** | {domain} | {access} | {badge} |"
        )
        company_last_node[slug] = node_id

        # Track stats for the clickable company directory
        stats = company_stats.get(slug, {"name": company, "country": country, "count": 0, "latest": pub_date})
        stats["count"] += 1
        stats["latest"] = max(stats["latest"], pub_date)
        company_stats[slug] = stats

        # 2. Queue append-only update for the main Top Models screen
        if top_flag and unique_key not in seen_top:
            top_node_id = f"T{counter:04d}"
            t_label = f"{pub_date} | {model_name}<br/>{company} ({country})<br/>{domain}"
            top_mermaid_lines.append(f'    {top_node_id}["{t_label}"]')
            top_mermaid_lines.append(f"    {top_last_node} --> {top_node_id}")
            top_table_rows.append(
                f"| {pub_date} | **{model_name}** | [{company}](companies/{slug}.md) | {country} | {domain} | {access} |"
            )
            top_last_node = top_node_id
            seen_top.add(unique_key)

        seen_models.add(unique_key)

    if not company_updates:
        print("No new models to append.")
        return

    # Write append-only updates to each company file
    for slug, data in company_updates.items():
        filepath = COMPANIES_DIR / f"{slug}.md"
        content = ensure_company_file(filepath, data["name"])
        mermaid_block = "\n".join(data["mermaid"]) + "\n    %% APPEND_HERE"
        rows_block = "\n".join(data["rows"]) + "\n<!-- APPEND_ROW -->"
        content = content.replace("    %% APPEND_HERE", mermaid_block, 1)
        content = content.replace("<!-- APPEND_ROW -->", rows_block, 1)
        filepath.write_text(content, encoding="utf-8")

    # Update main README.md (append top models + refresh clickable company index)
    readme = README_PATH.read_text(encoding="utf-8")
    if top_mermaid_lines:
        top_m_block = "\n".join(top_mermaid_lines) + "\n    %% APPEND_TOP_MODELS"
        top_r_block = "\n".join(top_table_rows) + "\n<!-- APPEND_TOP_ROW -->"
        readme = readme.replace("    %% APPEND_TOP_MODELS", top_m_block, 1)
        readme = readme.replace("<!-- APPEND_TOP_ROW -->", top_r_block, 1)

    # Rebuild the clickable company index table
    dir_lines = [
        "<!-- COMPANIES_START -->",
        "| Company | Country | Total Models | Latest Release |",
        "| :--- | :--- | :---: | :---: |",
    ]
    for slug, s in sorted(company_stats.items(), key=lambda x: (-x[1]["count"], x[1]["name"])):
        dir_lines.append(
            f"| [{s['name']}](companies/{slug}.md) | {s['country']} | {s['count']} | {s['latest']} |"
        )
    dir_lines.append("<!-- COMPANIES_END -->")
    readme = re.sub(
        r"<!-- COMPANIES_START -->.*?<!-- COMPANIES_END -->",
        "\n".join(dir_lines),
        readme,
        flags=re.DOTALL,
    )
    README_PATH.write_text(readme, encoding="utf-8")

    # Persist state
    state.update(
        {
            "counter": counter,
            "top_last_node": top_last_node,
            "company_last_node": company_last_node,
            "seen_models": sorted(seen_models),
            "seen_top_models": sorted(seen_top),
            "company_stats": company_stats,
        }
    )
    STATE_PATH.write_text(json.dumps(state, indent=2), encoding="utf-8")
    print(f"Updated {len(company_updates)} companies and added {len(top_table_rows)} top models.")


if __name__ == "__main__":
    main()