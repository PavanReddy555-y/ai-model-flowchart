# Global AI Model Release Flowchart

Data sourced from Epoch AI (CC-BY 4.0).

```mermaid
flowchart TD
    START(["Global AI Model Timeline"])
        M0001["2026-01-19 | GLM 4.7 Flash<br/>Z.ai Zhipu AI (China)<br/>Domain: Language"]
    START --> M0001
    M0002["2026-01-25 | Qwen3-Max-Thinking<br/>Alibaba (China)<br/>Domain: Language"]
    M0001 --> M0002
    M0003["2026-01-27 | Helix 02<br/>Figure AI (United States of ...)<br/>Domain: Robotics"]
    M0002 --> M0003
    M0004["2026-01-27 | Solar Pro 3<br/>Upstage (South Korea)<br/>Domain: Language"]
    M0003 --> M0004
    M0005["2026-02-02 | Kimi K2.5<br/>Moonshot (China)<br/>Domain: Language"]
    M0004 --> M0005
    M0006["2026-02-02 | Qwen3-Coder-Next<br/>Alibaba (China)<br/>Domain: Language"]
    M0005 --> M0006
    M0007["2026-02-02 | Step 3.5 Flash<br/>StepFun (China)<br/>Domain: Language"]
    M0006 --> M0007
    M0008["2026-02-05 | Claude Opus 4.6<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0007 --> M0008
    M0009["2026-02-05 | GPT-5.3 Codex<br/>OpenAI (United States of ...)<br/>Domain: Language"]
    M0008 --> M0009
    M0010["2026-02-09 | Composer 1.5<br/>Cursor (United States of ...)<br/>Domain: Language"]
    M0009 --> M0010
    M0011["2026-02-12 | GLM-5<br/>Z.ai Zhipu AI (China)<br/>Domain: Language"]
    M0010 --> M0011
    M0012["2026-02-12 | GPT-5.3-Codex-Spark<br/>OpenAI (United States of ...)<br/>Domain: Language"]
    M0011 --> M0012
    M0013["2026-02-12 | MiniMax-M2.5<br/>MiniMax (China)<br/>Domain: Language"]
    M0012 --> M0013
    M0014["2026-02-12 | Seedance 2.0<br/>ByteDance (China)<br/>Domain: Image generation,Video,Audio"]
    M0013 --> M0014
    M0015["2026-02-14 | Doubao Seed 2.0 Code<br/>ByteDance (China)<br/>Domain: Language"]
    M0014 --> M0015
    M0016["2026-02-14 | Doubao Seed 2.0 Lite<br/>ByteDance (China)<br/>Domain: Language,Vision,Multimodal,..."]
    M0015 --> M0016
    M0017["2026-02-14 | Doubao Seed 2.0 Mini<br/>ByteDance (China)<br/>Domain: Language,Vision,Multimodal,..."]
    M0016 --> M0017
    M0018["2026-02-14 | Doubao-Seed-2.0 Pro<br/>ByteDance (China)<br/>Domain: Language,Vision,Multimodal,..."]
    M0017 --> M0018
    M0019["2026-02-15 | Qwen3.5 397B-A17B<br/>Alibaba (China)<br/>Domain: Language,Vision"]
    M0018 --> M0019
    M0020["2026-02-16 | Qwen 3.5 Plus hosted 397B-A17B<br/>Alibaba (China)<br/>Domain: N/A"]
    M0019 --> M0020
    M0021["2026-02-17 | Claude Sonnet 4.6<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0020 --> M0021
    M0022["2026-02-17 | DreamZero<br/>Nvidia (United States of ...)<br/>Domain: Robotics"]
    M0021 --> M0022
    M0023["2026-02-17 | Grok 4.20<br/>xAI (United States of ...)<br/>Domain: Language"]
    M0022 --> M0023
    M0024["2026-02-19 | Arcee Trinity Large<br/>Prime Intellect,Arcee AI (United States of ...)<br/>Domain: Language"]
    M0023 --> M0024
    M0025["2026-02-19 | Gemini 3.1 Pro<br/>Google DeepMind (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0024 --> M0025
    M0026["2026-02-20 | Mercury 2<br/>Inception Labs (United States of ...)<br/>Domain: Language"]
    M0025 --> M0026
    M0027["2026-02-23 | Reve 1.5<br/>Reve (United States of ...)<br/>Domain: Image generation"]
    M0026 --> M0027
    M0028["2026-02-24 | Qwen3.5-0.8B<br/>Alibaba (China)<br/>Domain: Language"]
    M0027 --> M0028
    M0029["2026-02-24 | Qwen3.5-122B-A10B<br/>Alibaba (China)<br/>Domain: Language"]
    M0028 --> M0029
    M0030["2026-02-24 | Qwen3.5-27B<br/>Alibaba (China)<br/>Domain: Language"]
    M0029 --> M0030
    M0031["2026-02-24 | Qwen3.5-2B<br/>Alibaba (China)<br/>Domain: Language"]
    M0030 --> M0031
    M0032["2026-02-24 | Qwen3.5-35B-A3B<br/>Alibaba (China)<br/>Domain: Language"]
    M0031 --> M0032
    M0033["2026-02-24 | Qwen3.5-4B<br/>Alibaba (China)<br/>Domain: Language"]
    M0032 --> M0033
    M0034["2026-02-24 | Qwen3.5-9B<br/>Alibaba (China)<br/>Domain: Language"]
    M0033 --> M0034
    M0035["2026-02-25 | Qwen 3.5 Flash hosted 35B-A3B<br/>Alibaba (China)<br/>Domain: N/A"]
    M0034 --> M0035
    M0036["2026-03-01 | SWE 1.6<br/>Cognition (United States of ...)<br/>Domain: Language"]
    M0035 --> M0036
    M0037["2026-03-03 | Gemini 3.0 Flash-lite<br/>Google DeepMind (United States of ...)<br/>Domain: Language"]
    M0036 --> M0037
    M0038["2026-03-03 | Gemini 3.1 Flash-Lite<br/>Google (United States of ...)<br/>Domain: Language,Multimodal"]
    M0037 --> M0038
    M0039["2026-03-05 | GPT-5.4<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0038 --> M0039
    M0040["2026-03-05 | GPT-5.4 Pro<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0039 --> M0040
    M0041["2026-03-11 | Nemotron 3 Super<br/>Nvidia (United States of ...)<br/>Domain: Language"]
    M0040 --> M0041
    M0042["2026-03-16 | Mistral Small 4<br/>Mistral AI (France)<br/>Domain: Language,Multimodal,Vision"]
    M0041 --> M0042
    M0043["2026-03-17 | GPT-5.4 Mini<br/>OpenAI (United States of ...)<br/>Domain: Language"]
    M0042 --> M0043
    M0044["2026-03-17 | GPT-5.4 Nano<br/>OpenAI (United States of ...)<br/>Domain: Language"]
    M0043 --> M0044
    M0045["2026-03-18 | MiMo-V2-Omni<br/>Xiaomi Corp (China)<br/>Domain: Vision,Language,Audio,Video"]
    M0044 --> M0045
    M0046["2026-03-18 | MiMo-V2-Pro<br/>Xiaomi Corp (China)<br/>Domain: Language"]
    M0045 --> M0046
    M0047["2026-03-18 | MiniMax-M2.7<br/>MiniMax (China)<br/>Domain: Language"]
    M0046 --> M0047
    M0048["2026-03-19 | Composer 2<br/>Cursor (United States of ...)<br/>Domain: Language"]
    M0047 --> M0048
    M0049["2026-03-19 | MAI-Image-2<br/>Microsoft (United States of ...)<br/>Domain: Image generation"]
    M0048 --> M0049
    M0050["2026-03-29 | Qwen3.5-Omni-Flash<br/>Alibaba (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0049 --> M0050
    M0051["2026-03-29 | Qwen3.5-Omni-Plus<br/>Alibaba (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0050 --> M0051
    M0052["2026-03-30 | Mercury Edit 2<br/>Inception Labs (United States of ...)<br/>Domain: Language"]
    M0051 --> M0052
    M0053["2026-04-01 | Qwen 3.6 Plus<br/>Alibaba (China)<br/>Domain: Language,Multimodal"]
    M0052 --> M0053
    M0054["2026-04-01 | Trinity Large Thinking<br/>Arcee AI (United States of ...)<br/>Domain: Language"]
    M0053 --> M0054
    M0055["2026-04-02 | Gemma 4 26B A4B<br/>Google DeepMind (United States of ...)<br/>Domain: Language"]
    M0054 --> M0055
    M0056["2026-04-02 | Gemma 4 31B IT<br/>Google DeepMind (United States of ...)<br/>Domain: Language"]
    M0055 --> M0056
    M0057["2026-04-02 | MAI-Transcribe-1<br/>Microsoft (United States of ...)<br/>Domain: Language,Audio,Speech"]
    M0056 --> M0057
    M0058["2026-04-05 | MolmoAct 2<br/>Allen Institute for AI,Univ... (United States of ...)<br/>Domain: Vision,Language,Robotics"]
    M0057 --> M0058
    M0059["2026-04-07 | Claude Mythos Preview<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal"]
    M0058 --> M0059
    M0060["2026-04-07 | GLM-5.1<br/>Z.ai Zhipu AI (China)<br/>Domain: Language"]
    M0059 --> M0060
    M0061["2026-04-07 | SWE-1.6<br/>Cognition (United States of ...)<br/>Domain: Language"]
    M0060 --> M0061
    M0062["2026-04-08 | Muse Spark<br/>Meta AI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0061 --> M0062
    M0063["2026-04-09 | EXAONE 4.5<br/>LG AI Research (South Korea)<br/>Domain: Language,Multimodal"]
    M0062 --> M0063
    M0064["2026-04-14 | GPT-5.4-Cyber<br/>OpenAI (United States of ...)<br/>Domain: Cybersecurity,Language"]
    M0063 --> M0064
    M0065["2026-04-14 | Gemini Robotics-ER 1.6<br/>Google (United States of ...)<br/>Domain: Robotics,Multimodal,Vision,..."]
    M0064 --> M0065
    M0066["2026-04-14 | MAI-Image-2-Efficient<br/>Microsoft (United States of ...)<br/>Domain: Image generation"]
    M0065 --> M0066
    M0067["2026-04-14 | Qwen 3.6 35B-A3B<br/>Alibaba (China)<br/>Domain: Language,Vision,Multimodal"]
    M0066 --> M0067
    M0068["2026-04-15 | Gemini Flash 3.1 TTS<br/>Google DeepMind (United States of ...)<br/>Domain: Audio"]
    M0067 --> M0068
    M0069["2026-04-16 | Claude Opus 4.7<br/>Anthropic (United States of ...)<br/>Domain: Language"]
    M0068 --> M0069
    M0070["2026-04-16 | π0.7 pi-0.7<br/>Physical Intelligence (United States of ...)<br/>Domain: Robotics,Vision"]
    M0069 --> M0070
    M0071["2026-04-17 | Grok 4.3 Beta<br/>xAI (United States of ...)<br/>Domain: Language"]
    M0070 --> M0071
    M0072["2026-04-20 | Kimi K2.6<br/>Moonshot (China)<br/>Domain: Language"]
    M0071 --> M0072
    M0073["2026-04-21 | GPT Image 2<br/>OpenAI (United States of ...)<br/>Domain: Image generation"]
    M0072 --> M0073
    M0074["2026-04-21 | Ling-2.6-flash<br/>Ant Group (China)<br/>Domain: Language"]
    M0073 --> M0074
    M0075["2026-04-21 | Qwen 3.6-27B<br/>N/A (N/A)<br/>Domain: Language"]
    M0074 --> M0075
    M0076["2026-04-22 | MiMo-V2.5<br/>Xiaomi Corp (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0075 --> M0076
    M0077["2026-04-22 | Qwen3.6 27B<br/>Alibaba (China)<br/>Domain: Language,Vision,Multimodal"]
    M0076 --> M0077
    M0078["2026-04-23 | GPT-5.5<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0077 --> M0078
    M0079["2026-04-23 | GPT-5.5 Pro<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0078 --> M0079
    M0080["2026-04-23 | Grok Voice Think Fast 1.0<br/>xAI (United States of ...)<br/>Domain: Audio"]
    M0079 --> M0080
    M0081["2026-04-23 | MiMo-V2.5-Pro<br/>Xiaomi Corp (China)<br/>Domain: Language"]
    M0080 --> M0081
    M0082["2026-04-23 | Tencent Hy3 preview<br/>Tencent (China)<br/>Domain: Language"]
    M0081 --> M0082
    M0083["2026-04-24 | DeepSeek-V4-Flash<br/>DeepSeek (China)<br/>Domain: Language"]
    M0082 --> M0083
    M0084["2026-04-24 | DeepSeek-V4-Pro<br/>DeepSeek (China)<br/>Domain: Language"]
    M0083 --> M0084
    M0085["2026-04-28 | Doubao Seed 2.0 Lite Apr 2026<br/>ByteDance (China)<br/>Domain: Language,Vision,Multimodal,..."]
    M0084 --> M0085
    M0086["2026-04-29 | Granite 4.1 30B<br/>IBM (United States of ...)<br/>Domain: Language"]
    M0085 --> M0086
    M0087["2026-04-29 | Granite 4.1 8B<br/>IBM (United States of ...)<br/>Domain: Language"]
    M0086 --> M0087
    M0088["2026-04-29 | Mistral Medium 3.5<br/>Mistral AI (France)<br/>Domain: Language,Multimodal"]
    M0087 --> M0088
    M0089["2026-05-05 | GPT-5.5 Instant<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0088 --> M0089
    M0090["2026-05-07 | GPT-5.5 Cyber<br/>OpenAI (United States of ...)<br/>Domain: Cybersecurity"]
    M0089 --> M0090
    M0091["2026-05-09 | ERNIE 5.1<br/>Baidu (China)<br/>Domain: Language"]
    M0090 --> M0091
    M0092["2026-05-11 | TML-Interaction-Small<br/>Thinking Machines (United States of ...)<br/>Domain: Language,Multimodal,Audio,V..."]
    M0091 --> M0092
    M0093["2026-05-14 | Ring-2.6-1T<br/>Ant Group (China)<br/>Domain: Language"]
    M0092 --> M0093
    M0094["2026-05-18 | Composer 2.5<br/>Cursor (United States of ...)<br/>Domain: Language"]
    M0093 --> M0094
    M0095["2026-05-19 | Gemini 3.5 Flash<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Audio,V..."]
    M0094 --> M0095
    M0096["2026-05-19 | Qwen3.7-Max<br/>Alibaba (China)<br/>Domain: Language"]
    M0095 --> M0096
    M0097["2026-05-20 | Command A+<br/>Cohere,Cohere Labs formerly... (Canada,Canada)<br/>Domain: Language,Multimodal,Vision"]
    M0096 --> M0097
    M0098["2026-05-22 | Ink-2<br/>Cartesia (United States of ...)<br/>Domain: Speech,Audio"]
    M0097 --> M0098
    M0099["2026-05-28 | Claude Opus 4.8<br/>Anthropic (United States of ...)<br/>Domain: Language"]
    M0098 --> M0099
    M0100["2026-05-29 | Grok Build 0.1<br/>xAI (United States of ...)<br/>Domain: Language"]
    M0099 --> M0100
    M0101["2026-05-29 | Step 3.7 Flash<br/>StepFun (China)<br/>Domain: Language,Multimodal,Vision"]
    M0100 --> M0101
    M0102["2026-06-01 | MiniMax-M3<br/>MiniMax (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0101 --> M0102
    M0103["2026-06-02 | MAI-Code-1-Flash<br/>Microsoft (United States of ...)<br/>Domain: Language"]
    M0102 --> M0103
    M0104["2026-06-02 | MAI-Image-2.5<br/>Microsoft (United States of ...)<br/>Domain: Image generation"]
    M0103 --> M0104
    M0105["2026-06-02 | MAI-Image-2.5-Flash<br/>Microsoft (United States of ...)<br/>Domain: Image generation"]
    M0104 --> M0105
    M0106["2026-06-02 | MAI-Thinking-1<br/>Microsoft (United States of ...)<br/>Domain: Language"]
    M0105 --> M0106
    M0107["2026-06-02 | MAI-Transcribe-1.5<br/>Microsoft (United States of ...)<br/>Domain: Language,Audio,Speech"]
    M0106 --> M0107
    M0108["2026-06-02 | MAI-Voice-2<br/>Microsoft (United States of ...)<br/>Domain: Speech"]
    M0107 --> M0108
    M0109["2026-06-03 | Gemma 4 12B<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Audio"]
    M0108 --> M0109
    M0110["2026-06-03 | Qwen3.7-Plus<br/>Alibaba (China)<br/>Domain: Language,Vision,Multimodal"]
    M0109 --> M0110
    M0111["2026-06-03 | Reve 2.0<br/>Reve (United States of ...)<br/>Domain: Image generation"]
    M0110 --> M0111
    M0112["2026-06-04 | Nemotron 3 Ultra<br/>Nvidia (United States of ...)<br/>Domain: Language"]
    M0111 --> M0112
    M0113["2026-06-09 | Claude Fable 5<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal"]
    M0112 --> M0113
    M0114["2026-06-09 | Claude Mythos 5<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal"]
    M0113 --> M0114
    M0115["2026-06-09 | North Mini Code<br/>Cohere (Canada)<br/>Domain: Language"]
    M0114 --> M0115
    M0116["2026-06-10 | DiffusionGemma 26B-A4B<br/>DeepMind (United Kingdom)<br/>Domain: Language,Vision,Multimodal"]
    M0115 --> M0116
    M0117["2026-06-12 | Kimi K2.7 Code<br/>Moonshot (China)<br/>Domain: Language,Multimodal,Vision"]
    M0116 --> M0117
    M0118["2026-06-16 | GLM-5.2<br/>Z.ai Zhipu AI (China)<br/>Domain: Language"]
    M0117 --> M0118
    M0119["2026-06-23 | Doubao Seed 2.1 Pro<br/>ByteDance (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0118 --> M0119
    M0120["2026-06-23 | Doubao Seed 2.1 Turbo<br/>ByteDance (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0119 --> M0120
    M0121["2026-06-23 | Doubao Seed Evolving Nov 2026<br/>ByteDance (China)<br/>Domain: Language,Vision,Multimodal,..."]
    M0120 --> M0121
    M0122["2026-06-28 | Solar Open2 250B<br/>Upstage (South Korea)<br/>Domain: Language"]
    M0121 --> M0122
    M0123["2026-06-29 | LongCat-2.0<br/>Meituan Inc (China)<br/>Domain: Language"]
    M0122 --> M0123
    M0124["2026-06-30 | Claude Sonnet 5<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal"]
    M0123 --> M0124
    M0125["2026-07-02 | Gemma 4 E2B<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Vision,Speech,Mult..."]
    M0124 --> M0125
    M0126["2026-07-02 | Gemma 4 E4B<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Vision,Speech,Mult..."]
    M0125 --> M0126
    M0127["2026-07-06 | GPT-Realtime-2.1-Mini<br/>OpenAI (United States of ...)<br/>Domain: N/A"]
    M0126 --> M0127
    M0128["2026-07-06 | Tencent Hy3<br/>Tencent (China)<br/>Domain: Language"]
    M0127 --> M0128
    M0129["2026-07-07 | Muse Image<br/>Meta AI (United States of ...)<br/>Domain: Image generation"]
    M0128 --> M0129
    M0130["2026-07-08 | Grok 4.5<br/>xAI (United States of ...)<br/>Domain: Language"]
    M0129 --> M0130
    M0131["2026-07-08 | SWE-1.7<br/>Cognition (United States of ...)<br/>Domain: Language"]
    M0130 --> M0131
    M0132["2026-07-08 | Seedream 5.0 Pro<br/>ByteDance (China)<br/>Domain: Image generation"]
    M0131 --> M0132
    M0133["2026-07-09 | GPT-5.6 Luna<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0132 --> M0133
    M0134["2026-07-09 | GPT-5.6 Sol<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0133 --> M0134
    M0135["2026-07-09 | GPT-5.6 Terra<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0134 --> M0135
    M0136["2026-07-09 | Muse Spark 1.1<br/>Meta AI (United States of ...)<br/>Domain: Language"]
    M0135 --> M0136
    M0137["2026-07-09 | Reve 2.1<br/>Reve (United States of ...)<br/>Domain: Image generation"]
    M0136 --> M0137
    M0138["2026-07-15 | Inkling<br/>Thinking Machines (United States of ...)<br/>Domain: Language,Multimodal,Audio,V..."]
    M0137 --> M0138
    M0139["2026-07-16 | Kimi K3<br/>Moonshot (China)<br/>Domain: Language,Multimodal,Vision"]
    M0138 --> M0139
    M0140["2026-07-19 | Qwen 3.8 Max<br/>Alibaba (China)<br/>Domain: Language,Vision,Video"]
    M0139 --> M0140
    M0141["2026-07-21 | Gemini 3.5 Flash Cyber<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0140 --> M0141
    M0142["2026-07-21 | Gemini 3.5 Flash-Lite<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0141 --> M0142
    M0143["2026-07-21 | Gemini 3.6 Flash<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0142 --> M0143
    M0144["2026-07-23 | MAI-Image-2.5-Pro<br/>Microsoft (United States of ...)<br/>Domain: Image generation"]
    M0143 --> M0144
    M0145["2026-07-23 | MAI-Voice-2-Flash<br/>Microsoft (United States of ...)<br/>Domain: Speech"]
    M0144 --> M0145
    M0146["2026-07-24 | Claude Opus 5<br/>Anthropic (United States of ...)<br/>Domain: Language,Vision,Multimodal"]
    M0145 --> M0146
    M0147["2026-07-27 | Qwen3.7 Flash<br/>Alibaba (China)<br/>Domain: Language"]
    M0146 --> M0147
    M0148["2026-07-29 | A.X K2<br/>SK Telecom (South Korea)<br/>Domain: Language"]
    M0147 --> M0148
    M0149["2026-07-29 | GPT Live Transcribe<br/>OpenAI (United States of ...)<br/>Domain: Speech"]
    M0148 --> M0149
    M0150["2026-07-29 | GPT Transcribe<br/>OpenAI (United States of ...)<br/>Domain: Speech"]
    M0149 --> M0150
    M0151["2026-07-29 | Grok Voice 2.0<br/>xAI (United States of ...)<br/>Domain: Speech,Audio"]
    M0150 --> M0151
    M0152["2026-07-30 | Gemini Robotics ER 2<br/>Google DeepMind (United States of ...)<br/>Domain: Robotics"]
    M0151 --> M0152
    M0153["2026-07-30 | Inkling-Small<br/>Thinking Machines (United States of ...)<br/>Domain: Language,Multimodal,Audio,V..."]
    M0152 --> M0153
    M0154["2026-07-31 | DeepSeek V4 Flash 0731<br/>DeepSeek (China)<br/>Domain: Language"]
    M0153 --> M0154
    M0155["2026-07-31 | K-EXAONE 2.0<br/>LG AI Research (South Korea)<br/>Domain: Language"]
    M0154 --> M0155
    M0156["2026-08-05 | Muse Spark 1.2<br/>Meta AI (United States of ...)<br/>Domain: Language"]
    M0155 --> M0156
    M0157["2026-08-05 | SeedRealtime<br/>ByteDance (China)<br/>Domain: Language,Multimodal,Video,A..."]
    M0156 --> M0157
    M0158["2026-08-07 | Motif-3<br/>Motif Technologies (South Korea)<br/>Domain: Language"]
    M0157 --> M0158
    M0159["2026-08-08 | Qwen3.8-2.4T-A95B<br/>Alibaba (China)<br/>Domain: Language"]
    M0158 --> M0159
    M0160["2026-08-10 | Muse Glimmer<br/>Meta AI (United States of ...)<br/>Domain: Language,Multimodal"]
    M0159 --> M0160
    M0161["2026-08-11 | GPT-5.6 Cyber<br/>OpenAI (United States of ...)<br/>Domain: Cybersecurity,Language"]
    M0160 --> M0161
    M0162["2026-08-11 | MAI-Code-1.1-Flash<br/>Microsoft (United States of ...)<br/>Domain: Language,Vision,Multimodal"]
    M0161 --> M0162
    M0163["2026-08-11 | Nemotron 3.5 Lightning<br/>Nvidia (United States of ...)<br/>Domain: Language"]
    M0162 --> M0163
    M0164["2026-08-12 | Grok 4.6<br/>xAI (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0163 --> M0164
    M0165["2026-08-13 | DeepSeek V4 Pro 0813<br/>DeepSeek (China)<br/>Domain: Language"]
    M0164 --> M0165
    M0166["2026-08-13 | Gemini 3.7 Flash<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Audio,Video,Multim..."]
    M0165 --> M0166
    M0167["2026-08-13 | MAI-Cyber-1-Flash<br/>Microsoft (United States of ...)<br/>Domain: Cybersecurity,Language"]
    M0166 --> M0167
    M0168["2026-08-14 | GLM-5.3<br/>Z.ai Zhipu AI (China)<br/>Domain: Language"]
    M0167 --> M0168
    M0169["2026-08-14 | Qwen 3.8 27B<br/>Alibaba (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0168 --> M0169
    M0170["2026-08-19 | GEN-1.5<br/>Generalist (United States of ...)<br/>Domain: Robotics,Language,Multimodal"]
    M0169 --> M0170
    M0171["2026-08-20 | GLM-5.3-Flash<br/>Z.ai Zhipu AI (China)<br/>Domain: Language,Vision,Multimodal"]
    M0170 --> M0171
    M0172["2026-08-28 | Tencent Hy4 preview<br/>Tencent (China)<br/>Domain: Language"]
    M0171 --> M0172
    M0173["2026-09-01 | Claude Fable 5.1<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0172 --> M0173
    M0174["2026-09-02 | Gemini 3.8 Flash<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Image g..."]
    M0173 --> M0174
    M0175["2026-09-02 | Muse Spark 1.3<br/>Meta AI (United States of ...)<br/>Domain: Language"]
    M0174 --> M0175
    M0176["2026-09-03 | GPT-6 Astra<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0175 --> M0176
    M0177["2026-09-03 | MAI-Transcribe-2<br/>Microsoft (United States of ...)<br/>Domain: Speech,Language,Audio"]
    M0176 --> M0177
    M0178["2026-09-03 | OpenEvidence Darwin<br/>OpenEvidence (N/A)<br/>Domain: Language,Medicine"]
    M0177 --> M0178
    M0179["2026-09-03 | OpenEvidence Osler<br/>OpenEvidence (N/A)<br/>Domain: Language,Medicine"]
    M0178 --> M0179
    M0180["2026-09-03 | OpenEvidence Sackett<br/>OpenEvidence (N/A)<br/>Domain: Language,Medicine"]
    M0179 --> M0180
    M0181["2026-09-03 | OpenEvidence Snow<br/>OpenEvidence (N/A)<br/>Domain: Language,Medicine"]
    M0180 --> M0181
    M0182["2026-09-03 | WeatherNext 3<br/>Google DeepMind,Google Rese... (United States of ...)<br/>Domain: Earth science"]
    M0181 --> M0182
    M0183["2026-09-04 | MAI-Image-2.6<br/>Microsoft (United States of ...)<br/>Domain: Image generation"]
    M0182 --> M0183
    M0184["2026-09-04 | MAI-Image-2.6-Flash<br/>Microsoft (United States of ...)<br/>Domain: Image generation"]
    M0183 --> M0184
    M0185["2026-09-08 | ChatGPT Images 2.5<br/>OpenAI (United States of ...)<br/>Domain: Image generation,Vision"]
    M0184 --> M0185
    M0186["2026-09-08 | GPT-Image-2.5 Flare<br/>OpenAI (United States of ...)<br/>Domain: Image generation"]
    M0185 --> M0186
    M0187["2026-09-08 | GPT-Image-2.5 Sunburst<br/>OpenAI (United States of ...)<br/>Domain: Image generation"]
    M0186 --> M0187
    M0188["2026-09-08 | Mercury 2.5<br/>Inception Labs (United States of ...)<br/>Domain: Language"]
    M0187 --> M0188
    M0189["2026-09-09 | DeepSeek V4.1 Flash<br/>DeepSeek (China)<br/>Domain: Language,Vision,Multimodal"]
    M0188 --> M0189
    M0190["2026-09-10 | Persimmon<br/>Humans& Humans and (N/A)<br/>Domain: Language"]
    M0189 --> M0190
    M0191["2026-09-10 | SWE-2<br/>Cognition (United States of ...)<br/>Domain: Language"]
    M0190 --> M0191
    M0192["2026-09-15 | Jev<br/>TypeSafe.ai (United States of ...)<br/>Domain: Language"]
    M0191 --> M0192
    M0193["2026-09-15 | Periodic Neon<br/>Periodic Labs (United States of ...)<br/>Domain: Language,Materials science"]
    M0192 --> M0193
    M0194["2026-09-18 | Step 5 Preview<br/>StepFun (China)<br/>Domain: Language,Vision,Multimodal"]
    M0193 --> M0194
    M0195["2026-09-20 | Qwen-Image-2.1<br/>Alibaba (China)<br/>Domain: Image generation"]
    M0194 --> M0195
    M0196["2026-09-21 | Grok 4.7<br/>xAI (United States of ...)<br/>Domain: Language"]
    M0195 --> M0196
    M0197["2026-09-22 | Claude Opus 5.5<br/>Anthropic (United States of ...)<br/>Domain: Language"]
    M0196 --> M0197
    M0198["2026-09-22 | FLUX 3 Action<br/>Black Forest Labs (Germany)<br/>Domain: Robotics,Multimodal,Video,V..."]
    M0197 --> M0198
    M0199["2026-09-22 | GPT-6 Luna<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0198 --> M0199
    M0200["2026-09-22 | GPT-6 Luna Decisions<br/>OpenAI (United States of ...)<br/>Domain: Language,Vision,Multimodal"]
    M0199 --> M0200
    M0201["2026-09-22 | GPT-6 Sol<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0200 --> M0201
    M0202["2026-09-22 | MiMo-V2.6 Flash<br/>Xiaomi Corp (China)<br/>Domain: Language"]
    M0201 --> M0202
    M0203["2026-09-22 | MiMo-V2.6 Pro<br/>Xiaomi Corp (China)<br/>Domain: Language"]
    M0202 --> M0203
    M0204["2026-09-23 | Nemotron 3.5 Bolt E4B<br/>Nvidia (United States of ...)<br/>Domain: Language,Vision,Multimodal,..."]
    M0203 --> M0204
    M0205["2026-09-28 | Claude Sonnet 5.5<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0204 --> M0205
    M0206["2026-09-29 | GPT-6.1 Sol<br/>OpenAI (United States of ...)<br/>Domain: Multimodal,Language,Vision"]
    M0205 --> M0206
    M0207["2026-09-29 | Mercury Voice<br/>Inception Labs (United States of ...)<br/>Domain: Language"]
    M0206 --> M0207
    M0208["2026-09-30 | Mercury Decide<br/>Inception Labs (United States of ...)<br/>Domain: Language"]
    M0207 --> M0208
    M0209["2026-10-01 | Grok Imagine Video 1.5 Lite<br/>xAI (United States of ...)<br/>Domain: Image generation,Video,Visi..."]
    M0208 --> M0209
    M0210["2026-10-01 | MAI-Transcribe-2-Streaming<br/>Microsoft (United States of ...)<br/>Domain: Speech,Language,Audio"]
    M0209 --> M0210
    M0211["2026-10-01 | MAI-Voice-2.1<br/>Microsoft (United States of ...)<br/>Domain: Speech"]
    M0210 --> M0211
    M0212["2026-10-01 | MAI-Voice-2.1-Flash<br/>Microsoft (United States of ...)<br/>Domain: Speech"]
    M0211 --> M0212
    M0213["2026-10-05 | Beam 1.0<br/>Reflection (United States of ...)<br/>Domain: Language"]
    M0212 --> M0213
    M0214["2026-10-06 | Gemini 3.6 Flash Image Nano Banana 2.1<br/>Google DeepMind (United States of ...)<br/>Domain: Image generation,Language"]
    M0213 --> M0214
    M0215["2026-10-06 | Mistral Large 4<br/>Mistral AI (France)<br/>Domain: Language,Multimodal,Vision"]
    M0214 --> M0215
    M0216["2026-10-07 | Claude Haiku 5.5<br/>Anthropic (United States of ...)<br/>Domain: Language,Vision"]
    M0215 --> M0216
    M0217["2026-10-09 | Qwen-Image-2.1-Pro<br/>Alibaba (China)<br/>Domain: Image generation"]
    M0216 --> M0217
    M0218["2026-10-12 | Muse Wonder<br/>Meta AI (United States of ...)<br/>Domain: Language,Vision,Video,Multi..."]
    M0217 --> M0218
    M0219["2026-10-12 | Muse Wonder Full<br/>Meta AI (United States of ...)<br/>Domain: Language,Vision,Video,Multi..."]
    M0218 --> M0219
    M0220["2026-10-13 | Gemini 4 Argon<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0219 --> M0220
    M0221["2026-10-14 | Grok Voice 3.0<br/>xAI (United States of ...)<br/>Domain: Language,Audio,Speech"]
    M0220 --> M0221
    M0222["2026-10-15 | Bonsai 2 9B<br/>PrismML (United States of ...)<br/>Domain: Language,Vision,Multimodal"]
    M0221 --> M0222
    M0223["2026-10-15 | GPT-Live-1.1<br/>OpenAI (United States of ...)<br/>Domain: Audio"]
    M0222 --> M0223
    M0224["2026-10-15 | GPT-Live-1.1 Quip<br/>OpenAI (United States of ...)<br/>Domain: Audio"]
    M0223 --> M0224
    M0225["2026-10-15 | Kling 4.0<br/>Kuaishou Technology (China)<br/>Domain: Image generation,Video,Audio"]
    M0224 --> M0225
    M0226["2026-10-15 | MAI-Base-2<br/>Microsoft (United States of ...)<br/>Domain: Language,Vision,Multimodal"]
    M0225 --> M0226
    M0227["2026-10-15 | Muse Spark Open<br/>Meta AI (United States of ...)<br/>Domain: Language,Multimodal,Vision,..."]
    M0226 --> M0227
    M0228["2026-10-16 | Mercury 3<br/>Inception Labs (United States of ...)<br/>Domain: Language"]
    M0227 --> M0228
    M0229["2026-10-17 | DeepSeek V4.1 Flash 1017<br/>DeepSeek (China)<br/>Domain: Language,Multimodal,Vision"]
    M0228 --> M0229
    M0230["2026-10-20 | Ampersand<br/>Humans& Humans and (N/A)<br/>Domain: Language"]
    M0229 --> M0230
    M0231["2026-10-21 | Mirendil-Base<br/>Mirendil (United States of ...)<br/>Domain: Language"]
    M0230 --> M0231
    M0232["2026-10-22 | Boba<br/>Humans& Humans and (N/A)<br/>Domain: Language"]
    M0231 --> M0232
    M0233["2026-10-22 | Canva Craft<br/>Canva (United States of ...)<br/>Domain: Image generation"]
    M0232 --> M0233
    M0234["2026-10-23 | Kimi K3.1 Pro<br/>Moonshot (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0233 --> M0234
    M0235["2026-10-26 | GPT-6.1 Terra<br/>OpenAI (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0234 --> M0235
    M0236["2026-10-27 | Genie 4<br/>Google DeepMind (United States of ...)<br/>Domain: 3D modeling,Language,Audio,..."]
    M0235 --> M0236
    M0237["2026-10-27 | MAI-Cyber-1.1-Flash<br/>Microsoft (United States of ...)<br/>Domain: Cybersecurity,Language"]
    M0236 --> M0237
    M0238["2026-10-27 | MAI-Image-2.7<br/>Microsoft (United States of ...)<br/>Domain: Image generation"]
    M0237 --> M0238
    M0239["2026-10-28 | Particle-1<br/>Particle (United States of ...)<br/>Domain: Language"]
    M0238 --> M0239
    M0240["2026-11-04 | Ripple-65B Preview<br/>Ricursive Intelligence (N/A)<br/>Domain: Language"]
    M0239 --> M0240
    M0241["2026-11-04 | SWE-2 Flash<br/>Cognition (United States of ...)<br/>Domain: Language"]
    M0240 --> M0241
    M0242["2026-11-05 | Inkling 2 Small<br/>Thinking Machines (United States of ...)<br/>Domain: Language,Vision,Multimodal"]
    M0241 --> M0242
    M0243["2026-11-09 | Claude Fable 5.2<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0242 --> M0243
    M0244["2026-11-09 | Claude Mythos 5.2<br/>Anthropic (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0243 --> M0244
    M0245["2026-11-09 | Muse Ember<br/>Meta AI (United States of ...)<br/>Domain: Language,Multimodal,Vision,..."]
    M0244 --> M0245
    M0246["2026-11-10 | Gemini 4 Carbon<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0245 --> M0246
    M0247["2026-11-12 | Gemini 4 Hydrogen<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Vision,..."]
    M0246 --> M0247
    M0248["2026-11-16 | Qwen4-Max<br/>Alibaba (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0247 --> M0248
    M0249["2026-11-17 | GPT-6.2 Astra<br/>OpenAI (United States of ...)<br/>Domain: Language,Vision,Multimodal"]
    M0248 --> M0249
    M0250["2026-11-17 | GPT-6.2 Sol<br/>OpenAI (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0249 --> M0250
    M0251["2026-11-18 | Gemini 4 Neon<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Multimodal,Vision,..."]
    M0250 --> M0251
    M0252["2026-11-20 | Inkling 2 Mini<br/>Thinking Machines (United States of ...)<br/>Domain: Language,Multimodal,Vision"]
    M0251 --> M0252
    M0253["2026-11-23 | GLM-5.4<br/>Z.ai Zhipu AI (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0252 --> M0253
    M0254["2026-12-01 | Amazon Ergo<br/>Amazon (United States of ...)<br/>Domain: Language"]
    M0253 --> M0254
        M0255["2026-06-05 | Gemma 4 31B IT QAT<br/>Google DeepMind (United States of ...)<br/>Domain: Language,Vision,Multimodal"]
    M0254 --> M0255
    M0256["2026-12-04 | Qwen4-35B-A3B<br/>Alibaba (China)<br/>Domain: Language,Multimodal,Vision,..."]
    M0255 --> M0256
    M0257["2026-12-08 | Muse Ember 1.1<br/>Meta AI (United States of ...)<br/>Domain: Language,Multimodal,Vision,..."]
    M0256 --> M0257
    M0258["2026-12-11 | GPT-6.3 Astra<br/>OpenAI (United States of ...)<br/>Domain: Language,Multimodal,Vision,..."]
    M0257 --> M0258
    %% APPEND_HERE
