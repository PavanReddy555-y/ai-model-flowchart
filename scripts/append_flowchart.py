import json
import re
from pathlib import Path
import pandas as pd

DATA_URL = "https://epoch.ai/data/all_ai_models.csv"
README_PATH = Path("README.md")
STATE_PATH = Path("state.json")
MARKER = "%% APPEND_HERE"
START_DATE = "2026-01-01"  # Adjust to control your starting cutoff


def clean_label(text: str, max_len: int = 45) -> str:
    """Escape characters that can break Mermaid node syntax."""
    if pd.isna(text):
        return "N/A"
    cleaned = re.sub(r'["`\[\]\(\)\{\}<>]', "", str(text)).strip()
    return (cleaned[: max_len - 3] + "...") if len(cleaned) > max_len else cleaned


def main() -> None:
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    seen = set(state["seen_models"])
    last_node = state["last_node_id"]
    counter = state["counter"]

    # Fetch and sort chronologically by Publication date
    df = pd.read_csv(DATA_URL)
    df["Publication date"] = pd.to_datetime(df["Publication date"], errors="coerce")
    df = df.dropna(subset=["Model", "Publication date"])
    df = df[df["Publication date"] >= START_DATE].sort_values(
        by=["Publication date", "Model"], ascending=True
    )

    new_lines = []
    for _, row in df.iterrows():
        pub_date = row["Publication date"].strftime("%Y-%m-%d")
        model_name = clean_label(row["Model"])
        org = clean_label(row.get("Organization", "Unknown"), 30)
        country = clean_label(row.get("Country (of organization)", "Global"), 20)
        domain = clean_label(row.get("Domain", "General"), 30)

        unique_key = f"{pub_date}::{model_name}"
        if unique_key in seen:
            continue

        counter += 1
        node_id = f"M{counter:04d}"
        label = f"{pub_date} | {model_name}<br/>{org} ({country})<br/>Domain: {domain}"

        new_lines.append(f'    {node_id}["{label}"]')
        new_lines.append(f"    {last_node} --> {node_id}")

        last_node = node_id
        seen.add(unique_key)

    if not new_lines:
        print("No new models to append.")
        return

    readme_text = README_PATH.read_text(encoding="utf-8")
    if MARKER not in readme_text:
        raise ValueError(f"Marker '{MARKER}' not found in README.md")

    # Insert new nodes strictly above the marker without touching prior content
    appended_block = "\n".join(new_lines) + f"\n    {MARKER}"
    updated_readme = readme_text.replace(MARKER, appended_block, 1)
    README_PATH.write_text(updated_readme, encoding="utf-8")

    # Save updated state
    state["last_node_id"] = last_node
    state["counter"] = counter
    state["seen_models"] = sorted(seen)
    STATE_PATH.write_text(json.dumps(state, indent=2), encoding="utf-8")
    print(f"Appended {len(new_lines) // 2} new models.")


if __name__ == "__main__":
    main()