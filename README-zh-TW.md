[English](README.md) · **v0.9.3** · 2026-12-22 · [GitHub 發布版](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.3) · 未經同儕審查

# Hopfion 環閃電假說：形成時限與觀測檢驗

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25522537.svg)](https://doi.org/10.5281/zenodo.25522537)

**Kris Lai** · Aomi Labs · [ORCID](https://orcid.org/0009-0000-2223-4826) · [k@aomilabs.com](mailto:k@aomilabs.com)

部分球狀閃電事件的起點，會不會是一個磁通彼此鏈結的渦環？Hopfion 假說提出，磁鏈結、氣體環流與發光的先後順序，有機會區分短暫磁核與純流體渦環。

**[閱讀全文](markdown/zh-TW/hypothesis-zh-TW.md) · [PDF](output/pdf/hypothesis-zh-TW.pdf) · [驗證與遷移說明](markdown/zh-TW/VERIFICATION-REPORT-zh-TW.md)**

**主要限制。** 在 4,200 K、7.2 S/m、0.10 m 的參考情境，磁擴散約需 90.5 ns。即使場強達 100 mT，理想阿爾芬穿越仍需 325 µs。在此狀態下，磁場難以靠整體自由鬆弛成形。更早的受驅動階段仍待檢驗。以上為模型輸入與推算，目前尚未證實大氣中存在 Hopfion。

![R/a = 0.5, 1, 2 · i = 0°, 45°, 90°](assets/projection.png)

**合成影像。** 均勻發光區經高斯模糊後的投影，白線為各張影像的半峰值輪廓。環可能看起來像實心，只靠輪廓無法確認磁鏈結。詳見附錄 A。

## 如何區分三種模型？

| 模型 | 檢驗問題 |
|---|---|
| A · 流體渦環 | 在相同浮力與剪切條件下，沒有磁通鏈結能否產生相同氣流？ |
| B · 短暫 Hopfion 候選 | 鏈結是否早於環流或與其重疊，並先於發光消退？ |
| C · 受驅動 Hopfion 候選 | 鏈結磁場能否與發光同時維持，且由可量測的來源補充能量？ |

本文優先檢驗模型 B。[Zhao 等人（2024）](https://doi.org/10.1109/TPS.2024.3382930) 在實驗室觀察到球形發光體逐漸形成渦環。其流場量測提供對照，檢驗磁鏈結仍需重建磁場。

## 重現計算

從專案根目錄使用 Python 3.12 執行。驗證過程無須下載模擬資料。

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-check.txt
python scripts/verify.py
python analysis/benchmarks.py
python analysis/optics.py
python analysis/figures.py
```

[PDF 與可編輯 LaTeX 建置](latex/README.md) 需要 Tectonic 和繁體中文字型。[磁流體](contrib/the_well_mhd/)與[湍流](contrib/the_well_turbulence/)套件供探索使用。v0.9 修訂了欄位選取與輸出格式，舊掃描結果須重新產生。

## 如何引用

引用特定研究結果時，請使用 v0.9.3 的版本 DOI。引用整個持續發展的研究專案時，可使用概念 DOI，它永遠指向最新版本。只有在談到舊版文字時才引用 v0.7。

> Lai, K. (2026). *Hopfion (Ring) Lightning Hypothesis — Formation Timescales and Observational Tests*（Hopfion 環閃電假說：形成時限與觀測檢驗）(Version 0.9.3) [Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25522537

```bibtex
@misc{lai2026hopfion,
  author    = {Lai, Kris},
  title     = {Hopfion (Ring) Lightning Hypothesis --- Formation Timescales and Observational Tests},
  year      = {2026},
  version   = {0.9.3},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25522537},
  url       = {https://doi.org/10.5281/zenodo.25522537},
  note      = {Preprint, not peer reviewed}
}
```

| 項目 | 連結 |
|---|---|
| v0.9.3 版本 DOI | [10.5281/zenodo.25522537](https://doi.org/10.5281/zenodo.25522537) |
| 全部版本（概念 DOI） | [10.5281/zenodo.17510336](https://doi.org/10.5281/zenodo.17510336) |
| v0.7 歷史 DOI | [10.5281/zenodo.17510337](https://doi.org/10.5281/zenodo.17510337) |
| Zenodo 紀錄 | [https://zenodo.org/records/25522537](https://zenodo.org/records/25522537) |
| GitHub 發布版 | [v0.9.3](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.3) |
| 作者 | Kris Lai，Aomi Labs，[ORCID 0009-0000-2223-4826](https://orcid.org/0009-0000-2223-4826) |
| 授權 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

典藏的 PDF 與 LaTeX 壓縮檔即 GitHub v0.9.3 發布版的檔案，與 Zenodo 典藏逐位元相同，PDF 內印有版本 DOI。引用資料另見 Zenodo 和 [CITATION.cff](CITATION.cff)。本文尚未經同儕審查。

## 版本歷史

- **v0.9.3**　新增對早期細絲模型的反對意見 [76]，以及 1990 年渦環困住火花放電磁場的計算 [77]。方程、時間尺度與投影結果與 v0.9.2 相同。[Zenodo](https://zenodo.org/records/25522537) · [GitHub 發布版](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.3)。
- **v0.9.2**　新增 16 筆文獻、與既有模型及壽命估計的比較，並標明各比較文獻的證據等級。方程、時間尺度與投影結果與 v0.9.1 相同。[Zenodo](https://zenodo.org/records/25513593) · [GitHub 發布版](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.2)。
- **v0.9.1**　僅更正作者所屬單位為 Aomi Labs，研究內容與 v0.9 相同。[Zenodo](https://zenodo.org/records/25218839) · [GitHub 發布版](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9.1)。
- **v0.9**　[僅 GitHub 發布版](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/releases/tag/v0.9)，未曾存入 Zenodo。歡迎提出修正或反證。
- **v0.8**　[物理修正與 v0.7 歷史檢查表](https://github.com/djchrisssssss/hopfion-ring-lightning-hypothesis/blob/29a96378eb11c2a762ce41d2fd8d1ab40c8f8dbe/markdown/zh-TW/VERIFICATION-REPORT-zh-TW.md)。早期 52 項檢查未發現量綱、正規化與動力學問題。
- **v0.7**　[舊版典藏](https://doi.org/10.5281/zenodo.17510337)

## 共同創作

本假說由以下 AI 模型與工具協助共同創作：

**AI 模型：**
- [Claude Sonnet 4.5](https://anthropic.com/)（Anthropic）— 理論初稿
- [GPT-5](https://openai.com/)（OpenAI）— 理論審訂與結構整合
- [Claude Opus 4](https://anthropic.com/)（Anthropic）— 文件搬運與格式化
- [Claude Opus 5.5](https://anthropic.com/)（Anthropic）— v0.8 物理重新審查、修正與定量檢驗
- [Claude Sonnet 5.5](https://anthropic.com/)（Anthropic）— v0.9.1 單位更正、Zenodo 典藏與引用同步
- [Claude Opus 5.6](https://anthropic.com/)（Anthropic）— v0.9.2–v0.9.3 文獻核對、先行研究比較與發布準備

**工具：**
- [OpenAI Codex](https://openai.com/codex/) — v0.9 論文修訂、數值檢查、程式修正與排版
- [OpenClaw](https://github.com/openclaw/openclaw) — AI 閘道器與代理人執行環境
- [Claude Code](https://claude.ai/claude-code) — Anthropic 的代理人編程工具；用於 v0.9.1、v0.9.2 與 v0.9.3 發布、PDF 建置與 Zenodo 典藏

---

## 授權

本作品採用 [Creative Commons 姓名標示 4.0 國際授權條款 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.zh-hant) 授權。

您可以自由分享與改作本作品，惟須適當標註出處。

[contrib/](contrib/) 內的兩個選用套件各自標示 BSD-3-Clause 授權。
