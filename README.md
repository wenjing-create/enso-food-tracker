# enso-food-tracker
A thorough analysis of the impact of the El Niño phenomenon on the global agricultural market.

enso-food-tracker/
├── data/
│   ├── raw/                  # 原始下载（ONI、产量、价格、库存）
│   ├── interim/              # 清洗对齐后的分析表
│   └── README.md             # 每个数据的来源、版本、下载脚本说明
├── src/
│   ├── w_enso/               # W层：ENSO事件识别与峰值判定
│   ├── i_exposure/           # I层：产区-作物暴露矩阵
│   ├── p_pass_through/       # P层：产量→库存→价格的传导检验
│   └── f_funds/              # F层：资金/预期是否已定价
├── notebooks/
│   ├── 01_enso_event_card.ipynb
│   ├── 02_exposure_matrix.ipynb
│   ├── 03_pass_through_gate.ipynb
│   └── 04_falsification_log.ipynb
├── outputs/
│   ├── figures/
│   └── judgement_cards/      # 每个环节的“通过/未通过”卡片
├── environment.yml
└── README.md                 # 项目定位、框架图、当前状态
