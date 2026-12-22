# Hopfion 環閃電假說：形成時限與觀測檢驗

## 摘要

閃電放電能否產生一個渦環，其中的磁力線像 Hopf 映射的纖維那樣彼此鏈結？我們提出這種構型，嘗試解釋部分球狀閃電事件。我們比較流體渦環、短暫受磁場組織的環，以及持續由外部驅動的磁環。三者都可能呈現圓形影像，差別在於磁結構、環流與亮度如何共同演化。

在 4,200 K、導電率 7.2 S/m、磁場變化尺度 0.10 m 的參考情境，磁擴散時間約 90.5 ns。即使假設磁場達 100 mT，理想阿爾芬穿越時間仍為 325 µs。這項差距同時挑戰該狀態下的自由鬆弛成環機制與秒級磁場維持機制。更早的受驅動階段仍有可能，但尚未建模。本文提出同步觀測與磁力線鏈結的檢驗方法，目前尚未辨識出大氣中的 Hopfion。

## 元資料

- **作者**　Kris Lai · Aomi Labs · [ORCID 0009-0000-2223-4826](https://orcid.org/0009-0000-2223-4826)
- **版本**　v0.9.3 · 2026-12-22 · 研究假說 · 未經同儕審查 · 初稿 2025-10-30 · CC BY 4.0
- **典藏**　Zenodo v0.9.3 [10.5281/zenodo.25522537](https://doi.org/10.5281/zenodo.25522537)（全部版本：[10.5281/zenodo.17510336](https://doi.org/10.5281/zenodo.17510336)）。舊稿為 [Zenodo v0.7](https://doi.org/10.5281/zenodo.17510337)。
- **揭露**　撰稿與檢查採用 AI 輔助。[專案說明](../../README-zh-TW.md) 列出工具，[驗證報告](VERIFICATION-REPORT-zh-TW.md) 說明檢驗範圍。

## 第1章　圓形影像背後的環

潛水員吹出的氣泡環可以一邊上升，一邊維持輪廓。這種環流讓人想到一個發光體如何整體移動。水下氣泡有表面張力形成的界面，冷空氣包圍的熱氣體缺少這層界面。普通渦環的渦線也可以彼此沒有鏈結。這個類比提供了幾何直覺，磁場的角色還需獨立檢驗。

**Hopfion 核心假說**主張，部分事件形成時，放電可能組織出緊湊的環形磁核，核內的磁通彼此鏈結。周圍的發光區可能遮蔽磁核。短暫版本假定磁場擴散後，氣體運動或化學過程仍保留早期組織的痕跡。持續版本則需要持續供能。「球狀閃電」仍用來描述觀測現象，避免事先指定成因。

三種觀測的意義不同。環形影像約束發射率分布，量得的環流辨認氣體運動，重建出鏈結的磁通才可檢驗所提拓撲。附錄 A 量化單靠影像可能產生的歧義。

## 第2章　什麼證據能支持 Hopfion？

### 2.1　理想參考構型

將複數對 (u, v) 正規化為 |u|² + |v|² = 1，可將 S³ 到 S² 的 Hopf 映射寫為 [16, 17, 19]

```
n = (2 Re(u v*), 2 Im(u v*), |u|² − |v|²).
```

對 (u, v) 同時施加相位旋轉，會在固定的 n 上描出一個圓。不同纖維的鏈結數絕對值為 1。若主張嚴格的 Hopf 構型，就須給出邊界行為明確的連續映射、其不變量，以及纖維和磁場的對應。磁場零點會讓 n = B/|B| 出現奇異性，磁力線也未必是此方向映射的原像。本文以理想纖維化為參考，先檢驗較弱的磁核鏈結命題。

1997 年的 Faddeev–Niemi 場論 [18] 含有高階導數穩定項 [39]，在下文的電阻性流體方程中沒有對應項。後續論文在雙成分電漿模型中提出結狀孤立子，並把球狀閃電列為可能的例子 [60, 61]，但沒有推導大氣中的壽命。[61] 的解帶有電場，作者認為單靠磁流體力學不足以描述。本文尚未求得能維持形狀的非線性孤立子解。真空電磁結 [8, 9, 20] 與材料中的場結構 [28–35] 展現的是不同方程與邊界下的可能性。在 Hopf 型的真空 Bateman 場中，閉合場線終會離開任何緊緻區域 [74]。單色電磁結可以停留原處，但在自由空間中的總能量發散 [71]。

### 2.2　螺旋度、鏈結與邊界

當 B = ∇ × A 且 B 沿封閉邊界相切，磁螺旋度具有規範不變性。對磁通為 Φᵢ 的細閉合磁通管 [21, 22, 25]，

```
H_m = ∫ A · B dV
    = Σᵢ (Twᵢ + Wrᵢ) Φᵢ² + 2 Σᵢ<ⱼ Lkᵢⱼ Φᵢ Φⱼ.
```

Tw、Wr 與 Lk 分別表示扭轉、捲曲與成對鏈結數。扭轉本身就能使 H_m 非零，異號貢獻則可能互相抵消。將物理場乘上非零常數 c，曲線形狀不變，H_m 卻乘上 c²。H_m 的單位是 Wb²，通常無法靠除以 (4π)² 得到整數 Hopf 荷。

大氣中的開放體積須指定無散度參考場 B_p = ∇ × A_p，使邊界每一點的法向磁場與原場相同。例如可採單連通盒內的位勢場。此時使用相對螺旋度 [25, 57]，

```
H_R = ∫ (A + A_p) · (B − B_p) dV.
```

應報告參考場、體積、邊界通量與重建不確定度。在沒有螺旋度通量的封閉系統，電阻項給出 dH_m/dt = −2 ∫ J · B / σ dV。開放系統還會透過邊界交換螺旋度。局部 A · B 依賴規範，對此密度設門檻所得區域與頻譜螺旋度比例均無法直接量得 H_R。

### 2.3　約束

孤立、有限能量的靜態系統受磁維里條件限制，需要外部支撐 [40]。在磁場沿邊界相切且外部磁場可忽略的特例，局部法向應力平衡給出 p_in + B²/(2μ₀) ≈ p_atm。在 50 mT，磁壓約為大氣壓的 1%。氣壓平衡仍容許混合、膨脹與磁通散失。由螺旋度得到的能量下限也取決於空間邊界 [36]。

以大氣壓約束電漿的想法由來已久。Shafranov [65] 推導出由外部氣壓支撐、帶螺旋電流的薄環平衡條件，並提到球狀閃電是動機之一。Tsui [13, 63] 以大氣壓平衡球形無力場電漿體。Wu 與 Chen [69] 則發現，其平衡態中不能存在無力場構型。Kaiser 與 Lortz [70] 討論電漿外磁場為零的平衡。Rañada 等人 [12] 假設球體緩慢膨脹，因此靜態平衡的結果不能直接判定其模型。比較各模型時，須說明邊界條件與構型是否靜態。

## 第3章　三種競爭解釋

| 模型 | 機制 | 預期時序 | 可區分的證據 |
|---|---|---|---|
| A · 流體渦環 | 浮力或剪切使氣體翻捲 | 放電磁場消退後仍可成環 | 匹配條件的流體對照可重現流動與發光 |
| B · 短暫 Hopfion 候選 | 早期鏈結磁通協助組織氣流 | 鏈結早於環流或與其重疊，先於發光消退 | 觀測到早期鏈結，且改變磁驅動會產生可重現的反應 |
| C · 受驅動 Hopfion 候選 | 外部來源補充電流與磁通 | 鏈結結構與發光同時維持 | 跟隨物體移動的場、鏈結證據與足夠輸入功率 |

模型 B 是本文優先檢驗的問題。無鏈結的放電也可能留下熱渦環，必須設為對照。三種模型只涵蓋候選成環機制，化學發光在三者中都可能有貢獻。過去已有人提出，磁結構無須外部驅動即可維持數秒 [12, 13]。§8A.1 表列的導電率在 0.10 m 尺度下都不支持這種持久性，因此本文不把它列為第四種模型。

## 第4章　動力學假設

我們採用單流體電阻性磁流體力學（MHD）估計尺度 [37]。設純量導電率 σ 均勻，黏滯應力張量為 Π，重力加速度為 g，

```
∇ · B = 0,                 μ₀ J = ∇ × B
∂ρ/∂t + ∇ · (ρv) = 0
ρ (∂v/∂t + v · ∇v) = −∇p + J × B + ∇ · Π + ρg
∂B/∂t = ∇ × (v × B) + η_m ∇²B
η_m = 1/(μ₀σ),             v_A = B / √(μ₀ρ)
Rm = v L/η_m,              S = v_A L/η_m
```

磁雷諾數 Rm 比較平流與磁擴散，Lundquist 數 S 比較磁擴散時間與理想阿爾芬穿越時間 [59]。兩者很大時，有利於在指定尺度採用磁凍結近似，穩定性仍需另證。靜止場即使衰減很慢，Rm 也可為 0。因此要比較實際時間尺度和邊界條件。

數值參考情境假定碰撞使帶電與中性成分耦合，ρ 因此採總質量密度。若導電率隨空間改變，擴散項應改為 −∇ × (η_m ∇ × B)。時變計算還需狀態方程、能量與物種演化、輻射、邊界驅動，並檢查碰撞頻率、霍爾漂移與離子相對中性粒子的滑移。本文尚未求解此初始邊界值問題。

## 第5章　以對照檢驗鏈結

對互不相交且有方向的閉合曲線，可用高斯積分計算帶正負號的鏈結數 [22, 25]。以下用參數 t 與 s 表示兩個單位圓，作為校準。

```
r₁ = (cos t, sin t, 0),    r₂ = (d + cos s, 0, sin s)
Δ = r₁ − r₂
Lk = (1/4π) ∫∫ Δ · (dr₁ × dr₂) / |Δ|³
```

在 d = 1，依此方向計算得 −1，反轉其中一條曲線則為 +1。當 d = 3，結果在數值精度內為零。這些合成對照只檢驗積分。單一鏈結對不足以確立 Hopf 纖維化。

實際檢驗應在重建的無散度場內，從分散的起點追蹤一族磁力線。分析前定義閉合與解析度容差，另列開放或無法判定的曲線，檢查起點、場的不確定度與邊界選擇的影響，並和本身扭轉但互不鏈結的對照場比較。不可手動補齊缺失弧段。無法穩定解析鏈結時，應將拓撲列為未定。

## 第6章　候選形成路徑

閃電回擊 [41] 提供電流與強烈梯度。我們假設非平面通道或交互作用的分支能將鏈結磁通注入緊湊區域，磁重聯可能使其脫離。超高壓放電的照片中曾出現閉合電流環，作者認為可能是球狀閃電的前身 [75]。閉合環本身不能證明磁通鏈結。Vlasov [77] 描述過相近的路徑：火花放電形成渦環，渦環再困住放電的磁場。該磁場只有環向分量，磁力線彼此不鏈結。若螺旋度的變化比能量鬆弛慢，磁場可能趨近滿足 ∇ × B = αB 的泰勒態 [23, 24, 38]。每一步都需要證據。自然事件中尚未觀測到這段完整過程。若沒有可辨識的放電，則需另行估計來源與形成率。

### 6A　螺旋度來源

理想直通道若只有圓形磁力線，各圓彼此沒有互鏈。取目標半徑 0.125 m、場強 50 mT，橫截面磁通尺度 Φ = Bπr² 為 2.45 × 10⁻³ Wb。若纏繞次數約為 1，則可用 Φ² ≈ 6.0 × 10⁻⁶ Wb² 作示例尺度。實際數值取決於環向與極向磁通及其正負號。

假設地磁場沿通道方向且為 50 µT，通道半徑 0.15 m、電流 30 kA、長度 0.30 m、外內半徑比 10，估得

```
Φ_ax = B_geo π r²,     Φ_az = (μ₀ I / 2π) ℓ ln(10)
2 Φ_ax Φ_az ≈ 2.93 × 10⁻⁸ Wb².
```

此估值約為示例尺度的 1/206，已假設有利的方向與捕獲條件。這項估算沒有計算實際穿越開放邊界的 H_R 通量。通道捲曲、分支鏈結與選擇性捕獲仍待量化。

### 6B　磁場來得及組織渦環嗎？

取 1 atm 的空氣、T = 4,200 K，以莫耳質量 0.029 kg/mol 代入理想氣體方程得到總密度 0.08415 kg/m³，設導電率 σ ≈ 7.2 S/m、L = 0.10 m。這些都是情境輸入，密度估算忽略成分變化。假設的均方根磁場決定磁能尺度，也作為估算速度的特徵場強。

```
τ_η = μ₀ σ L² ≈ 90.5 ns
τ_A = L / v_A,       S = τ_η / τ_A
```

| B (mT) | v_A (m/s) | τ_A (µs) | S |
|---|---|---|---|
| 10 | 30.8 | 3,252 | 2.78 × 10⁻⁵ |
| 50 | 154 | 650 | 1.39 × 10⁻⁴ |
| 100 | 308 | 325 | 2.78 × 10⁻⁴ |

![磁擴散、理想穿越與可見時間](../../assets/timescales.png)

**圖 1。** 時長採對數刻度。青綠色代表磁擴散，橘色為理想阿爾芬穿越，深藍色為 5 s 的可見時間對照。三者為不同物理量。20,000 K 的點只在擴散估算中更換指定的導電率。

即使場強達 100 mT，理想穿越時間仍約為擴散時間的 3,600 倍。固定密度與尺度時，要達 S = 1 需 σ ≈ 2.59 × 10⁴ S/m。這是敏感度計算。參考情境的 S 很小，無阻尼波難以維持，磁核也難靠自由阿爾芬鬆弛完成整體重整。這項估算沒有為外加電流建立磁場所需的時間設定普遍下限。

若提出更早的高溫階段，應以量測或模擬的 B(t)、ρ(t)、σ(t) 與 L(t) 檢查同一時段的 ∫dt/τ_A 和 ∫dt/τ_η。若能多次理想穿越而累積擴散很少，才有利於鬆弛。幾何改變時這兩個積分只供診斷。要證明鏈結還須交代注入收支、實際場演化和無磁組織的對照。

## 第7章　環境變數

應記錄通道幾何、電流歷程、氣壓、濕度、環境電場與磁場、風、氣膠以及是否接觸土壤。各項影響不同。土壤元素譜線約束成分 [1, 46]，風改變表觀漂移，外場可耦合到來源或儀器。本文未賦予這些變數經驗權重或通用擊穿門檻。檢驗觸發條件前，應先區分雲地閃電、室內和機艙報告 [4, 15, 41]。

## 第8章　磁場、熱能與可見壽命

在固定體積內，E_B 表示磁能，E_g 表示氣體動能、內能、化學能與重力位能之和，採一致的參考態。P_EM 是淨流入的坡印廷功率，W 是磁力對氣體做功的功率，P_out 是物質輸運、機械功、熱傳導與輻射的淨流出功率。輻射與低頻場分開計算。電阻性 MHD 的能量收支為 [37, 58]

```
P_J = ∫ J²/σ dV,          W = ∫ v · (J × B) dV
dE_B/dt = P_EM − W − P_J
dE_g/dt = W + P_J − P_out
d(E_B + E_g)/dt = P_EM − P_out
```

焦耳加熱把磁能轉為熱量。若再次把這部分列為離開整個系統的能量，就會重複計算。用 E/P 估計壽命，需指定能量庫與具代表性的正淨損失率。若改用隨物體移動的體積，邊界項也會改變。可見壽命另定義為扣背景後亮度超過指定門檻的時間，並註明波段和取樣間隔。

### 8A.1　擴散與導電率

| T (K) | σ (S/m) | τ_η (s) · L = 0.10 m | 5 s / τ_η |
|---|---|---|---|
| 3,000 | 0.41 | 5.15 × 10⁻⁹ | 9.70 × 10⁸ |
| 4,200 | 7.2 | 9.05 × 10⁻⁸ | 5.53 × 10⁷ |
| 6,000 | 390 | 4.90 × 10⁻⁶ | 1.02 × 10⁶ |
| 10,000 | 3,000 | 3.77 × 10⁻⁵ | 1.33 × 10⁵ |
| 20,000 | 10,000 | 1.26 × 10⁻⁴ | 3.98 × 10⁴ |

前 3 列採用 [self_consistency.py](../../analysis/self_consistency.py) 對不同物種分別套用 Saha 近似後取整的導電率，假設 NO 占 3%、Na 為 1 ppm、電子與中性粒子的碰撞截面為 10⁻¹⁹ m²。此估算未聯立共同電子平衡、詳細化學反應與非平衡動力學。後 2 列參照平衡輸運資料 [42] 設定數量級情境。保留位數是為方便重算。完全游離的 Spitzer 尺度律 [43] 無法直接外推至弱游離空氣。

若以 5 s 為目標，粗略擴散尺度要求 σ ≈ 3.98 × 10⁸ S/m。磁場振幅與磁能的衰減時間應分開估算。對波數為 k 的單一自由衰減模態，場振幅按 exp(−η_m k²t) 衰減，能量的指數速率為其兩倍。以半徑 0.125 m 的球為例，若 k 乘半徑取 π 或 4.493，則 5 s 的能量衰減時間約需 5 × 10⁹ 或 10¹⁰ S/m。這些邊界條件只作示例。取 v = 300 m/s，參考態的 Rm 約為 2.71 × 10⁻⁴，表中最高導電率下為 0.377。兩者都與所選流速有關。

損耗問題早有討論。Shafranov [65] 估計，小半徑約 1 cm、由氣壓約束的環，若無外部來源維持，電流約在 10 µs 內消失。Finkelstein 與 Rubinstein [64] 認為，能把電漿與空氣隔開的自生磁場，會在空氣邊界以歐姆熱耗盡能量，所需時間遠短於報告壽命。若接受報告的能量與時間，便須有外部供能。Rañada 等人 [12] 對 15,500–18,000 K 的流束取 σ 約 10⁴ S/m，得到約 80 m²/s 的磁擴散係數，並指出單靠擴散會使流束過快瓦解。本文表中末列採相同導電率，0.10 m 尺度的擴散時間為 1.26 × 10⁻⁴ s。

為解釋秒級壽命，Rañada 等人主張，流束間的冷空氣須先受熱，電流才能向外擴散，螺旋度損失因此延後數個數量級。絕緣空氣可以阻礙擴散，卻不會消除流束內部的電阻。這項延遲仍需以電阻性電流迴路計算檢驗。他們對 1、2、3 T 的有效磁場給出約 2.5、10、22 s 的壽命，指的是在螺旋度近似守恆的膨脹過程中，輻射功率由 100 W 降至 90 W 的時間，並非電阻衰減時間。後來的回顧 [62] 同樣依賴低電阻與螺旋度近似守恆。

Garrett [76] 曾對較早的細絲模型 [11] 提出兩點反對。他估計，半徑 50 µm、電流約 10⁵ A 的細絲會在約 10⁻¹¹ s 內夾縮或扭折。他也指出，螺旋度守恆的證明不適用於細絲，因為此時大部分螺旋度位於不導電的空氣中。無力場版本 [12] 以勞侖茲力為零回應夾縮問題，但單靠這項條件不能解決第二點。

Tsui [13] 提出，受螺旋度約束的磁場會依序經過多個無力場狀態，各步時間常數相加可達許多秒。摘要未提供可與本文參考態比較的溫度或導電率。維持無力場本身不會延長衰減。若 σ 均勻且 k 固定，線性無力場仍遵循前述指數衰減。要得到更長的壽命，須說明尺度、導電率或驅動如何改變。

### 8A.2　能量與浮力

直徑 25 cm 的球體體積 V 約 8.18 × 10⁻³ m³，依參考密度約含 0.69 g 氣體。儲存能量、可用熱量與從損害推估的能量應分開。

| 物理量 | 估值 | 假設 |
|---|---|---|
| 磁能 | 0.33 / 8.14 / 32.55 J | 體積 V 中均方根磁場 B = 10 / 50 / 100 mT |
| 整體動能尺度 | 0.31–31 J | 全部質量取 30–300 m/s |
| 額外顯熱焓 | ~3.36 kJ | c_p = 1,250 J/(kg K)，環境 293 K |
| 氧解離能 | ≤2.47 kJ | 起始質量固定，所有可用 O₂ 均解離 |

焓估值與解離上限是分開的敏感度估算。計算一致的總量須追蹤組成與熱容量，避免重複計入化學能。若調查推估的 kJ 量級 [45] 適用，示例磁場儲能不足以擔任主要能量庫。在相同壓力下，氣體密度約為環境的 7%。以球體阻力係數 1–0.5 估算，上升速度約 1.7–2.5 m/s。對照水平移動的目擊報告 [4] 時，還需考慮混合、風與顆粒負載。

### 8A.3　流動與外部驅動

若磁張力在相近曲率尺度上使流動轉彎，比較 ρv² 與 B²/μ₀ 可得 v ≲ v_A。這是附條件的應力比較。在低 S 下，單靠這個比較無法證明磁場主導流動。流體渦環也可受壓力驅動。實驗室球馬克 [38] 的邊界、輸運與驅動均不同，無法只按溫度換算壽命。

模型 C 若要維持 10 mT，單是補回上述兩個示例模態的磁能損失，在 4,200 K 約需 5 × 10⁷–9 × 10⁷ W，在 20,000 K 約需 3 × 10⁴–7 × 10⁴ W。這是指定導電率下補充磁能的速率，產生的熱還須列入氣體收支。實際驅動源、耦合效率與移熱方式仍待說明。

## 第9章　觀測能約束什麼

Zhao 等人 [56] 在 Gatchina 放電實驗中使用粒子影像測速與雷射光片，觀察到實驗室的發光體由最初的球形逐漸形成渦環。此結果讓環流出現時間成為可觀測量，並提供模型 A 的對照。該量測追蹤的是氣流。自然事件是否有磁鏈結仍須獨立研究。

發光體分裂未必涉及磁重聯。即使忽略邊界與電阻項並假定螺旋度近似守恆，分離的兩個磁通系統在閉合細管近似下也容許

```
H_parent ≈ H₁ + H₂ + 2 Lk₁₂ Φ₁ Φ₂.
```

互鏈項為零時，在相同單位下 +2 與 −1 的總和為 +1。守恆本身容許異號。這個收支反例沒有證明特定的分裂動力學途徑。影片中的表觀旋轉方向也無法直接量出磁螺旋度的正負號。

透明障礙物可能讓光與場穿透，同時阻隔載流氣體。另一側再度出現、沿導體移動與突然釋放大量能量均需額外機制。第 8A.2 節的示例磁場僅靠儲存的磁能無法提供 kJ 量級爆炸所需的能量。

## 第10章　區分模型的觀測流程

### 10.1　檢視事件前先指定訊號

未飽和的校準影像、可取得的流場診斷、多站向量磁場，以及放電電流或其獨立替代量，應採共同時鐘。重建距離、方位與不確定度。用偏離來源的測站與未產生發光體的相似放電估計背景。記錄削波、死時間、儀器響應、取樣間隔與同步誤差。將約 1 ms 或更短的快速瞬態與持續數秒、跟隨發光體移動的訊號分開。低頻儀器可能完全錯過瞬態。

假設沿偶極軸量測，距中心 d 處取 B_axis(d) = f_d B_ref (r/d)³，其中 r = 0.125 m、B_ref = 50 mT。有效表面極點偶極比例 f_d 為獨立輸入。內部以環向場為主時，外部偶極可能很小。

| f_d | 1 m (µT) | 10 m (nT) |
|---|---|---|
| 1 | 97.66 | 97.66 |
| 0.01 | 0.98 | 0.98 |
| 0 | 0 | 0 |

表中只列偶極項。例如特定時長與波形下，若 1 m 處校準後的軸向上限為 5 µT，在此幾何中嚴格低於上限的訊號給出 f_d < 0.0512，仍容許 0.01 的案例。實際上限應將試驗波形注入背景紀錄，報告不同振幅、時間與方位的回收率。本文沒有實測這項上限。

### 10.2　獨立光學檢驗

在 600 nm 的譜線，30–300 m/s 的速度在最大視線投影下會產生約 0.00006–0.0006 nm 的位移。取 Landé 因子為 1，10–100 mT 對應的單一塞曼分量位移約為 0.00017–0.0017 nm。應比較相對兩側的邊緣，並在模擬展寬、譜線混合、儀器響應與影像內抵消後估計 Stokes V。上述是訊號尺度。判斷能否檢出仍需雜訊模型與校準後的譜線輪廓。

### 10.3　判讀規則

| 觀測 | 判讀 | 剩餘歧義 |
|---|---|---|
| 較晚出現的環流符合流體對照 | A 足以解釋這些觀測量 | 仍可能有未解析的前驅現象 |
| 鏈結磁通早於流動且先於發光衰減 | 支持 B 的時序 | 匹配熱輸入並改變磁驅動，檢驗因果關係 |
| 持續磁場跟隨發光體 | 對照持續外部電流，檢驗 C | 須重建鏈結並核對功率收支 |
| 無可回收磁場訊號 | 僅排除高於校準上限的指定訊號 | 仍可能有弱場、屏蔽、快變或幾何抵消 |

針對指定事件類型，事先訂出最低鏈結磁通、時長與允許幾何。若經驗證的場重建排除模型 B 或 C 在整個允許時窗內所需的鏈結，就排除該組參數。涵蓋不足時列為無法判讀。單靠外部磁力計通常無法唯一重建內部磁拓撲。電漿外磁場為零的平衡 [70] 不會留下外部磁訊號，對應 §10.1 的 f_d = 0。重建方法仍應以實驗室對照檢查。

## 第11章　結論

Hopfion 假說最具辨識度的主張，在於形成時磁通如何組織。參考空氣電漿的磁結構衰減過快，難以支持自由的整體鬆弛或維持數秒的被動磁約束。這項損耗限制承接既有的電阻論證 [12, 64, 65]。短暫驅動後留下較長時間的發光氣流，仍是待驗可能。在控制磁驅動的條件下，比較鏈結、環流與發光的先後和時長，才有機會區分模型。在取得這些資料前，流體渦環仍是可行解釋。

## 先行研究與實驗對照

**磁結與 Hopf 映射。** 電磁結研究 [8, 9] 衍生出幾種球狀閃電模型，包括磁力線互相鏈結 [10, 11]、熱流束鏈結 [11] 與無力場磁結 [12]。[11, 12] 原文使用 knot（結）一詞。Donoso、Trueba 與 Rañada 在 2006 年的回顧中說明，圖示磁結由 Hopf 映射做成，任兩條磁力線的鏈結數為 1 [62]。Valverde 等人後來寫道，球狀閃電曾被假設為 hopfion [73]。Faddeev、Niemi 與合作者提出結狀電漿孤立子 [60, 61]。Kamchatnov 建構了拓撲 MHD 解 [26]，Smiet 等人模擬電阻性 MHD 的自組織 [27]。

**無力場與平衡。** Finkelstein 與 Rubinstein 以能量和壽命條件檢驗自約束電漿體 [64]。Tsui 以球形無力場描述球狀閃電 [13, 63]。Wu 與 Chen [69]、Kaiser 與 Lortz [70] 研究由大氣約束的電漿球。單有螺旋度或無力場結構，不能證明不同磁通管彼此鏈結。

**環與渦環。** Shafranov 分析載流的 MHD 環，並以流體渦旋作數學類比 [65]。Wooding 提出電漿渦環 [66]。Vlasov 計算過能困住火花放電磁場的渦環，電流由相對論電子承載 [77]。Johnson 把大部分能量置於環向磁場 [48]。Seward 將球狀閃電與自旋電漿環比較，並以自旋解釋球形外觀 [50, 67]。Funaro 提出環形區域內的旋轉電磁波，其中有些構型外觀像球，拓撲仍為環 [68]。Keul 報告過環形目擊案例 [47]。

**實驗室放電與電磁結。** Alexeff 與 Rader 拍到高壓放電中的閉合電流環 [75]。Koloc 報告人造發光電漿體可維持數毫秒至數十毫秒 [49]。Zhao 等人觀察到球形發光體演變為渦環 [56]。Cameron 建議用天線以特殊幾何電離空氣，重新檢視磁結假說 [71]。後續產生這類場的天線設計仍是數值提案 [72]。

成環、磁鏈結與持續發光是三項不同主張，證明其中一項不等於證明其他兩項。下表據此比較最相近的模型。

| 既有模型 | 幾何與鏈結 | 壽命處理 | 本文最接近的模型 | 本文補充 |
|---|---|---|---|---|
| Rañada 等人 [11, 12] | 球內互相鏈結的流束 | 螺旋度近似守恆下膨脹數秒 | 無驅動的持久磁結 | 在同一參考態比較形成與損耗 |
| Donoso 等人 [62] | 由 Hopf 映射做成的磁結 | 以低電阻與螺旋度定性解釋 | 無驅動的持久磁結 | 分開檢驗理想纖維化與電漿鏈結核心 |
| Faddeev、Niemi 與合作者 [60, 61] | 結狀且鏈結的磁通管 | 未給大氣壽命 | 無直接對應 | 空氣中的電阻尺度 |
| Tsui [13, 63] | 球形無力場 | 多步衰減合計許多秒 [13] | 無驅動的持久磁場 | 指定衰減模態所需的導電率 |
| Finkelstein 與 Rubinstein [64] | 電漿體，後改為輝光放電 | 歐姆損耗快於報告壽命 | C 的供能概念 | 鏈結檢驗與短暫磁核替代方案 |
| Shafranov [65] | 帶螺旋電流的薄環 | 1 cm 時電流約 10 µs 衰減 | 無驅動的磁環，未主張鏈結 | 形成時間與投影 |
| Wooding [66] | 電漿渦環 | 本文未評估 | A | 分開檢驗磁場與流動歷程 |
| Vlasov [77] | 困住環向磁場的渦環，磁力線不鏈結 | 單一算例中，電流層約 2 s，渦環約 4 s | 無驅動的磁環，未主張鏈結 | 弱游離空氣中的電阻損耗 |
| Johnson [48] | 環向磁場 | 由磁場與電流的作用補回損失電荷 | 無驅動的磁環，未主張鏈結 | 分別檢驗鏈結與功率 |
| Koloc [49] | 類球馬克電漿體 | 報告為數毫秒至數十毫秒 | 無驅動的磁化電漿體，無直接對應 | 分開記錄磁場與光學歷程 |
| Seward [50, 67] | 自旋中空環 | 低壓下報告超過 200 ms | 無驅動的磁環，未主張鏈結 | 固定形狀環的軸比 |
| Funaro [68] | 環形或 Hill 型渦旋 | 以旋轉波定性解釋 | 無直接對應 | 分開檢驗環流、鏈結與發光 |
| Zhao 等人 [56] | 球形發光體變為渦環 | 電流停止後數百毫秒 | A | 在流場量測外加入磁場檢驗 |
| Cameron 等人 [71, 72] | 自由空間的結 [71]、天線陣列的結 [72] | 單色場，[72] 由外部源維持 | 僅類比 C 的外部源 | 電阻性電漿中的損耗時間 |

部分比較僅依據摘要。[驗證報告](VERIFICATION-REPORT-zh-TW.md)列出哪些文獻讀到全文。

**本文貢獻。** 磁結、無力場電漿體、電漿環、困住放電磁場的渦環，以及這些磁場的快速電阻損耗，都早於本文。本文在同一參考態比較形成與損耗時間，量化光學薄環的投影，並提出觀測流程，以鏈結、環流與發光的先後區分三種模型。

| 其他模型或類比 | 機制或觀測 | 應做的比較 |
|---|---|---|
| 矽粒子網絡與放電 [14, 44] | 氧化可能維持發光 | 將光譜與粒子成分和 [1] 比較 |
| 窗邊電荷沉積 [15] | 外部電力供應 | 量測來源幾何和可得電流 |
| 水與微波放電 [51, 52, 56] | 實驗室發光與流動 | 分開記錄磁場與光學歷程 |
| 感知解釋 [53, 54] | 提出雷電脈衝刺激機制 | 以獨立儀器對照目擊報告 |

行星際磁雲 [55] 提供另一種磁幾何比較，其電漿條件相差很大。各種類比都無法單獨確定自然事件的來源。

## 觀測數據　目擊調查與單一事件

調查數值 [1–7, 45] 彙整不同來源的報告。末欄列出個別量測的出處。

| 物理量 | 典型值 | 範圍 | 主要來源 |
|--------|--------|------|----------|
| **直徑** | ~20–35 cm | 數 cm 至 >1 m | Smirnov (1992) [45]：平均 23 ± 5 cm；Rayle (1966) [4]：中位數 ≈36 cm |
| **壽命** | ~3–10 s | ≲1 s 至 >1 min | Rayle [4]：中位數 ≈6 s，5–12% 超過 30 s；Smirnov [45]：~8 s |
| **形狀** | 大致球形 | 球形、卵形、不規則；偶有環狀/環面形報告 | Rayle [4]：87% 圓形；Smirnov [45]：91 ± 1% 球形；環面案例：Keul (1999) [47] |
| **顏色** | 白、紅、橙、黃（各 ~20%） | 藍、紫、綠合計 ~11% | Smirnov [45] |
| **運動** | 常為水平（Rayle 中占 54%），數 m/s | 靜止至 >27 m/s（Rayle 案例中占 17%） | Rayle [4]；[1] 中量測到 8.6 m/s |
| **能量** | 最可能值 ~6–7 kJ；對數常態平均 ~60 kJ | 範圍極寬；部分描述暗示 ~10⁶ J | Smirnov [45]；Rayle [4] |
| **溫度**（單一事件） | ~4,300 K（Si I）、~4,600 K（Fe I）、~8,750 K（O I）、~2,700 K（連續譜） | — | An 等人 (2022) [46]，針對 [1] 的事件 |
| **發光強度**（同一事件） | 壽命大部分時間為 ~5.9 × 10⁴ cd；初始階段最大值 1.24 × 10⁵ cd；光功率 ~4 kW | — | Wang 等人 (2018) [2] |
| **雷暴關聯** | Rayle 受訪者中 ~94%；Smirnov 彙編中 80 ± 10% | 部分室內/飛機報告 | Rayle [4]；Smirnov [45] |
| **終止方式** | 靜默消逝或爆炸（~50% 爆炸） | — | Smirnov [45] |
| **旋轉印象** | Rayle 目擊者中 56% | McNally 調查中主動提及者 ~10% | Rayle [4] |

溫度與發光強度來自同一次青海事件 [1, 2, 46]。報告的壽命為 1.64 s，在 0.9 km 外觀測到的表觀直徑約 5 m，不能當成物體的實際直徑。4,200 K 是情境輸入。各目擊調查有不同選擇效應，本文沒有建立描述用語和影像軸比門檻的校準關係。

## 實驗與數值 Hopfion 里程碑（2015–2023）

| 年份 | 作者 | 成就 | 系統 | 期刊 | DOI |
|------|------|------|------|------|-----|
| 2015 | Smiet 等人 | MHD 模擬中自組織結狀磁結構（數值模擬，非實驗） | 電漿（模擬） | *Phys. Rev. Lett.* 115, 095001 | [10.1103/PhysRevLett.115.095001](https://doi.org/10.1103/PhysRevLett.115.095001) |
| 2016 | Hall 等人 | 旋量 Bose-Einstein 凝聚體中首個量子結孤立子（暫態） | BEC | *Nature Phys.* 12, 478 | [10.1038/nphys3624](https://doi.org/10.1038/nphys3624) |
| 2017 | Ackerman & Smalyukh | 流體手性鐵磁體中的靜態三維拓撲孤立子 | 液晶 | *Nature Mater.* 16, 426 | [10.1038/nmat4826](https://doi.org/10.1038/nmat4826) |
| 2018 | Lee 等人 | BEC 量子模擬，其合成場與電流重現 Ranada-Trueba 模型的結狀組態（並非關於真實球狀閃電的證據） | BEC（合成電磁場） | *Sci. Adv.* 4, eaao3820 | [10.1126/sciadv.aao3820](https://doi.org/10.1126/sciadv.aao3820) |
| 2019 | Tai & Smalyukh | 自適應結的三維晶體（螺旋結子） | 液晶 | *Science* 365, 1449 | [10.1126/science.aay1638](https://doi.org/10.1126/science.aay1638) |
| 2021 | Kent 等人 | Ir/Co/Pt 多層中首個磁性 hopfion | 磁性多層 | *Nature Commun.* 12, 1562 | [10.1038/s41467-021-21846-5](https://doi.org/10.1038/s41467-021-21846-5) |
| 2021 | Sugic 等人 | 光學 skyrmionic hopfion（量測 Skyrme 數 0.945；理想值 1） | 結構光 | *Nature Commun.* 12, 6785 | [10.1038/s41467-021-26171-5](https://doi.org/10.1038/s41467-021-26171-5) |
| 2023 | Zheng 等人 | 首次在晶體（B20 型 FeGe）中觀測到 hopfion 環，並與 skyrmion 弦耦合 | 手性磁體 | *Nature* 623, 718 | [10.1038/s41586-023-06658-5](https://doi.org/10.1038/s41586-023-06658-5) |

這些系統的序參量、穩定作用與邊界條件各不相同，其結果提供在空氣中做受控比較的動機。

## 附錄 A　發光環的投影

既有研究以自旋 [50, 67]、Hill 型渦旋的外形 [68]，或環收縮成緊湊構型（[12] 轉引 Alexeff 與 Rader）解釋電漿環為何看似圓形。此處量化另一種情形，也就是形狀固定的環在有限模糊下的影像。

採用均勻發光、光學薄的區域 (√(x² + y²) − R)² + z² ≤ a²。R > a 時中央有孔，R = a 時收縮為一點，R < a 時填滿至中軸。最後一種情境描述發光包層，無法據此判定磁核拓撲。

設對視線的傾角為 i，等向取向下 c = cos i 均勻分布於 [0,1]。清晰外輪廓的寬度比 q = (Rc + a)/(R + a)。當 R 為正且門檻為 q ≥ 0.85，視角比例為 min(1, 0.15(1 + a/R))。在發光影像中，另以半峰值等高線沿兩條對稱軸的全寬定義 q。

| R/a | 清晰輪廓通過率 | 模糊發光影像通過率 | 正面中央亮度 / 峰值 |
|---|---|---|---|
| 0.5 | 45.0% | 52.3% | 1.000 |
| 1 | 30.0% | 27.1% | 1.000 |
| 2 | 22.5% | 20.2% | 0.951 |

![三種視角的合成投影](../../assets/projection.png)

**圖 2。** 合成視線積分影像採用標準差為 0.4(R + a) 的高斯點擴散函數。各圖以自身峰值正規化，白線為半峰值輪廓。當 R/a = 0.5，側視 q ≈ 0.814，通過 0.80 卻未達 0.85。當 R/a = 2，幾何孔洞幾乎可以隱沒。

[optics.py](../../analysis/optics.py) 對圓柱半徑與高度各用 m 個 Gauss–Legendre 節點，方位角採 4m 個樣本。投影到每外半徑 p 像素且四周留白的感測面，再以插值求半寬。在 (m,p) = (26,48) 與 (48,96) 時，視角比例差小於 0.1 個百分點。程式先以 11 個取向檢查單調性，再對 c 二分 14 次。這只檢查所列情境的解析度。[早期體素計算](../../analysis/torus_projection.py) 採用整數寬度與 3 種傾角。

真實發光包層、感測器飽和、光學模糊與視角選擇需要分別建模。圓形影像只能約束它們的組合。要檢驗可見環面，應先固定這些參數，將多視角亮度剖面與實心球及環形模型比較，再解讀中央變暗的意義。

## 參考文獻

### 球狀閃電觀測

[1] Cen, J., Yuan, P. & Xue, S. (2014). Observation of the optical and spectral characteristics of ball lightning. *Phys. Rev. Lett.* 112, 035001. DOI: [10.1103/PhysRevLett.112.035001](https://doi.org/10.1103/PhysRevLett.112.035001)

[2] Wang, H., Yuan, P., Cen, J. & Liu, G. (2018). Study on the luminous characteristics of a natural ball lightning. *Appl. Phys. Lett.* 112, 064103. DOI: [10.1063/1.5019318](https://doi.org/10.1063/1.5019318)

[3] Shmatov, M.L. & Stephan, K.D. (2019). Advances in ball lightning research. *J. Atmos. Sol.-Terr. Phys.* 195, 105115. DOI: [10.1016/j.jastp.2019.105115](https://doi.org/10.1016/j.jastp.2019.105115)

[4] Rayle, W.D. (1966). Ball lightning characteristics. NASA Technical Note TN D-3188. NTRS: [19660006027](https://ntrs.nasa.gov/citations/19660006027)

[5] Smirnov, B.M. (1987). The properties and the nature of ball lightning. *Phys. Rep.* 152, 177-226. DOI: [10.1016/0370-1573(87)90142-6](https://doi.org/10.1016/0370-1573(87)90142-6)

[6] Smirnov, B.M. (1993). Physics of ball lightning. *Phys. Rep.* 224, 151-236. DOI: [10.1016/0370-1573(93)90121-S](https://doi.org/10.1016/0370-1573(93)90121-S)

[7] Stenhoff, M. (1999). *Ball Lightning: An Unsolved Problem in Atmospheric Physics*. Kluwer Academic/Plenum. DOI: [10.1007/b115123](https://doi.org/10.1007/b115123)

### 電磁結/拓撲球狀閃電模型

[8] Ranada, A.F. (1989). A topological theory of the electromagnetic field. *Lett. Math. Phys.* 18, 97-106. DOI: [10.1007/BF00401864](https://doi.org/10.1007/BF00401864)

[9] Ranada, A.F. (1990). Knotted solutions of the Maxwell equations in vacuum. *J. Phys. A* 23, L815-L820. DOI: [10.1088/0305-4470/23/16/007](https://doi.org/10.1088/0305-4470/23/16/007)

[10] Ranada, A.F. & Trueba, J.L. (1996). Ball lightning an electromagnetic knot? *Nature* 383, 32. DOI: [10.1038/383032a0](https://doi.org/10.1038/383032a0)

[11] Ranada, A.F., Soler, M. & Trueba, J.L. (1998). A model of ball lightning as a magnetic knot with linked streamers. *J. Geophys. Res.* 103, 23309-23313. DOI: [10.1029/98JD01539](https://doi.org/10.1029/98JD01539)

[12] Ranada, A.F., Soler, M. & Trueba, J.L. (2000). Ball lightning as a force-free magnetic knot. *Phys. Rev. E* 62, 7181-7190. DOI: [10.1103/PhysRevE.62.7181](https://doi.org/10.1103/PhysRevE.62.7181)

[13] Tsui, K.H. (2003). Ball lightning as a magnetostatic spherical force-free field plasmoid. *Phys. Plasmas* 10, 4112-4117. DOI: [10.1063/1.1605949](https://doi.org/10.1063/1.1605949)

### 競爭理論模型

[14] Abrahamson, J. & Dinniss, J. (2000). Ball lightning caused by oxidation of nanoparticle networks from normal lightning strikes on soil. *Nature* 403, 519-521. DOI: [10.1038/35000525](https://doi.org/10.1038/35000525)

[15] Lowke, J.J., Smith, D., Nelson, K.E., Crompton, R.W. & Murphy, A.B. (2012). Birth of ball lightning. *J. Geophys. Res.* 117, D19107. DOI: [10.1029/2012JD017921](https://doi.org/10.1029/2012JD017921)

### Hopfion 數學與場論

[16] Hopf, H. (1931). Uber die Abbildungen der dreidimensionalen Sphare auf die Kugelflache. *Math. Ann.* 104, 637-665. DOI: [10.1007/BF01457962](https://doi.org/10.1007/BF01457962)

[17] Whitehead, J.H.C. (1947). An expression of Hopf's invariant as an integral. *PNAS* 33, 117-123. DOI: [10.1073/pnas.33.5.117](https://doi.org/10.1073/pnas.33.5.117)

[18] Faddeev, L. & Niemi, A.J. (1997). Stable knot-like structures in classical field theory. *Nature* 387, 58-61. DOI: [10.1038/387058a0](https://doi.org/10.1038/387058a0)

[19] Arrayas, M., Bouwmeester, D. & Trueba, J.L. (2017). Knots in electromagnetism. *Phys. Rep.* 667, 1-61. DOI: [10.1016/j.physrep.2016.11.001](https://doi.org/10.1016/j.physrep.2016.11.001)

[20] Irvine, W.T.M. & Bouwmeester, D. (2008). Linked and knotted beams of light. *Nature Phys.* 4, 716-720. DOI: [10.1038/nphys1056](https://doi.org/10.1038/nphys1056)

### MHD 拓撲與磁螺旋度

[21] Woltjer, L. (1958). A theorem on force-free magnetic fields. *PNAS* 44, 489-491. DOI: [10.1073/pnas.44.6.489](https://doi.org/10.1073/pnas.44.6.489)

[22] Moffatt, H.K. (1969). The degree of knottedness of tangled vortex lines. *J. Fluid Mech.* 35, 117-129. DOI: [10.1017/S0022112069000991](https://doi.org/10.1017/S0022112069000991)

[23] Taylor, J.B. (1974). Relaxation of toroidal plasma and generation of reverse magnetic fields. *Phys. Rev. Lett.* 33, 1139-1141. DOI: [10.1103/PhysRevLett.33.1139](https://doi.org/10.1103/PhysRevLett.33.1139)

[24] Taylor, J.B. (1986). Relaxation and magnetic reconnection in plasmas. *Rev. Mod. Phys.* 58, 741-763. DOI: [10.1103/RevModPhys.58.741](https://doi.org/10.1103/RevModPhys.58.741)

[25] Berger, M.A. & Field, G.B. (1984). The topological properties of magnetic helicity. *J. Fluid Mech.* 147, 133-148. DOI: [10.1017/S0022112084002019](https://doi.org/10.1017/S0022112084002019)

[26] Kamchatnov, A.M. (1982). Topological soliton in magnetohydrodynamics. *Sov. Phys. JETP* 55, 69-73. arXiv: [physics/0409093](https://arxiv.org/abs/physics/0409093)

### 實驗與數值 Hopfion 實現

[27] Smiet, C.B. et al. (2015). Self-organizing knotted magnetic structures in plasma. *Phys. Rev. Lett.* 115, 095001. DOI: [10.1103/PhysRevLett.115.095001](https://doi.org/10.1103/PhysRevLett.115.095001)

[28] Hall, D.S. et al. (2016). Tying quantum knots. *Nature Phys.* 12, 478-483. DOI: [10.1038/nphys3624](https://doi.org/10.1038/nphys3624)

[29] Lee, W. et al. (2018). Synthetic electromagnetic knot in a three-dimensional skyrmion. *Sci. Adv.* 4, eaao3820. DOI: [10.1126/sciadv.aao3820](https://doi.org/10.1126/sciadv.aao3820)

[30] Kent, N. et al. (2021). Creation and observation of Hopfions in magnetic multilayer systems. *Nature Commun.* 12, 1562. DOI: [10.1038/s41467-021-21846-5](https://doi.org/10.1038/s41467-021-21846-5)

[31] Sugic, D. et al. (2021). Particle-like topologies in light. *Nature Commun.* 12, 6785. DOI: [10.1038/s41467-021-26171-5](https://doi.org/10.1038/s41467-021-26171-5)

[32] Zheng, F. et al. (2023). Hopfion rings in a cubic chiral magnet. *Nature* 623, 718-723. DOI: [10.1038/s41586-023-06658-5](https://doi.org/10.1038/s41586-023-06658-5)

### 凝態物質 Hopfion

[33] Ackerman, P.J. & Smalyukh, I.I. (2017). Static three-dimensional topological solitons in fluid chiral ferromagnets and colloids. *Nature Mater.* 16, 426-432. DOI: [10.1038/nmat4826](https://doi.org/10.1038/nmat4826)

[34] Tai, J.-S.B. & Smalyukh, I.I. (2019). Three-dimensional crystals of adaptive knots. *Science* 365, 1449-1453. DOI: [10.1126/science.aay1638](https://doi.org/10.1126/science.aay1638)

[35] Rybakov, F.N. et al. (2022). Magnetic hopfions in solids. *APL Mater.* 10, 111113. DOI: [10.1063/5.0099942](https://doi.org/10.1063/5.0099942)

### 教科書與回顧

[36] Arnold, V.I. & Khesin, B.A. (2021). *Topological Methods in Hydrodynamics*. 2nd ed. Springer. DOI: [10.1007/978-3-030-74278-2](https://doi.org/10.1007/978-3-030-74278-2)

[37] Biskamp, D. (1993). *Nonlinear Magnetohydrodynamics*. Cambridge UP. DOI: [10.1017/CBO9780511599965](https://doi.org/10.1017/CBO9780511599965)

[38] Bellan, P.M. (2000). *Spheromaks: A Practical Application of Magnetohydrodynamic Dynamos and Plasma Self-Organization*. Imperial College Press. DOI: [10.1142/p121](https://doi.org/10.1142/p121)

### v0.8 新增

[39] Derrick, G.H. (1964). Comments on nonlinear wave equations as models for elementary particles. *J. Math. Phys.* 5, 1252-1254. DOI: [10.1063/1.1704233](https://doi.org/10.1063/1.1704233)

[40] Freidberg, J.P. (2014). *Ideal MHD*. Cambridge University Press. DOI: [10.1017/CBO9780511795046](https://doi.org/10.1017/CBO9780511795046)

[41] Rakov, V.A. & Uman, M.A. (2003). *Lightning: Physics and Effects*. Cambridge University Press. DOI: [10.1017/CBO9781107340886](https://doi.org/10.1017/CBO9781107340886)

[42] D'Angola, A. et al. (2008). Thermodynamic and transport properties in equilibrium air plasmas in a wide pressure and temperature range. *Eur. Phys. J. D* 46, 129-150. DOI: [10.1140/epjd/e2007-00305-4](https://doi.org/10.1140/epjd/e2007-00305-4)

[43] Spitzer, L. (1962). *Physics of Fully Ionized Gases*. 2nd ed. Interscience.

[44] Paiva, G.S., Pavão, A.C., de Vasconcelos, E.A., Mendes, O. Jr. & da Silva, E.F. Jr. (2007). Production of ball-lightning-like luminous balls by electrical discharges in silicon. *Phys. Rev. Lett.* 98, 048501. DOI: [10.1103/PhysRevLett.98.048501](https://doi.org/10.1103/PhysRevLett.98.048501)

[45] Smirnov, B.M. (1992). Observational properties of ball lightning. *Sov. Phys. Usp.* 35, 650-670. DOI: [10.1070/PU1992v035n08ABEH002254](https://doi.org/10.1070/PU1992v035n08ABEH002254)

[46] An, T., Yuan, P., Cen, J., Xue, S., Wan, R., Deng, H., Liu, G. & Wang, X. (2022). Temperature of apparent natural ball lightning obtained by examination of the spectra. *Phys. Plasmas* 29, 113503. DOI: [10.1063/5.0098329](https://doi.org/10.1063/5.0098329)

[47] Keul, A.G. (1999). Two exceptional ball lightning cases. *J. Meteorol. (UK)* 24, 178-179.

[48] Johnson, P.O. (1965). Ball lightning and self-containing electromagnetic fields. *Am. J. Phys.* 33, 119-123. DOI: [10.1119/1.1971261](https://doi.org/10.1119/1.1971261)

[49] Koloc, P.M. (1999). Some results of artificially produced ball lightning formation in atmospheric air. *IEEE ICOPS'99 Abstracts*, p. 191. DOI: [10.1109/PLASMA.1999.829470](https://doi.org/10.1109/PLASMA.1999.829470)

[50] Seward, C. (1997). Compact toroidal properties compared to ball lightning. *IEEE ICOPS'97 Abstracts*, pp. 320-321. DOI: [10.1109/PLASMA.1997.605182](https://doi.org/10.1109/PLASMA.1997.605182)

[51] Versteegh, A., Behringer, K., Fantz, U., Fussmann, G., Jüttner, B. & Noack, S. (2008). Long-living plasmoids from an atmospheric water discharge. *Plasma Sources Sci. Technol.* 17, 024014. DOI: [10.1088/0963-0252/17/2/024014](https://doi.org/10.1088/0963-0252/17/2/024014)

[52] Dikhtyar, V. & Jerby, E. (2006). Fireball ejection from a molten hot spot to air by localized microwaves. *Phys. Rev. Lett.* 96, 045002. DOI: [10.1103/PhysRevLett.96.045002](https://doi.org/10.1103/PhysRevLett.96.045002)

[53] Peer, J. & Kendl, A. (2010). Transcranial stimulability of phosphenes by long lightning electromagnetic pulses. *Phys. Lett. A* 374, 2932-2935. DOI: [10.1016/j.physleta.2010.05.023](https://doi.org/10.1016/j.physleta.2010.05.023)

[54] Peer, J., Cooray, V., Cooray, G. & Kendl, A. (2010). Erratum and addendum to "Transcranial stimulability of phosphenes by long lightning electromagnetic pulses". *Phys. Lett. A* 374, 4797-4799. DOI: [10.1016/j.physleta.2010.09.071](https://doi.org/10.1016/j.physleta.2010.09.071)

[55] Ivanov, K.G. & Harshiladze, A.F. (1985). Interplanetary hydromagnetic clouds as flare-generated spheromaks. *Solar Phys.* 98, 379-386. DOI: [10.1007/BF00152467](https://doi.org/10.1007/BF00152467)

### v0.9 新增

[56] Zhao, S. et al. (2024). Visualization of a Toroidal Vortex Structure Forming in the Laboratory Ball Lightning of the Gatchina Discharge. *IEEE Transactions on Plasma Science* 52, 1193–1202. DOI: [10.1109/TPS.2024.3382930](https://doi.org/10.1109/TPS.2024.3382930)

[57] Yang, K.E., Wheatland, M.S. & Gilchrist, S.A. (2020). Relative Magnetic Helicity Based on a Periodic Potential Field. *Astrophysical Journal* 894, 151. DOI: [10.3847/1538-4357/ab8810](https://doi.org/10.3847/1538-4357/ab8810)

[58] Franck, E., Hölzl, M., Lessig, A. & Sonnendrücker, E. (2015). Energy conservation and numerical stability for the reduced MHD models of the non-linear JOREK code. *ESAIM: Mathematical Modelling and Numerical Analysis* 49, 1331–1365. DOI: [10.1051/m2an/2015014](https://doi.org/10.1051/m2an/2015014)

[59] Taylor, J.B. & Newton, S.L. (2015). Special topics in plasma confinement. *Journal of Plasma Physics* 81, 205810501. DOI: [10.1017/S0022377815000707](https://doi.org/10.1017/S0022377815000707)

### v0.9.2 新增

[60] Faddeev, L. & Niemi, A.J. (2000). Magnetic geometry and the confinement of electrically conducting plasmas. *Phys. Rev. Lett.* 85, 3416–3419. DOI: [10.1103/PhysRevLett.85.3416](https://doi.org/10.1103/PhysRevLett.85.3416)

[61] Faddeev, L., Freyhult, L., Niemi, A.J. & Rajan, P. (2002). Shafranov's virial theorem and magnetic plasma confinement. *J. Phys. A: Math. Gen.* 35, L133–L139. DOI: [10.1088/0305-4470/35/11/101](https://doi.org/10.1088/0305-4470/35/11/101)

[62] Donoso, J.M., Trueba, J.L. & Rañada, A.F. (2006). The riddle of ball lightning: a review. *The Scientific World Journal* 6, 254–278. DOI: [10.1100/tsw.2006.48](https://doi.org/10.1100/tsw.2006.48)

[63] Tsui, K.H. (2001). Force-free field model of ball lightning. *Phys. Plasmas* 8, 687–689. DOI: [10.1063/1.1343511](https://doi.org/10.1063/1.1343511)

[64] Finkelstein, D. & Rubinstein, J. (1964). Ball lightning. *Phys. Rev.* 135, A390–A396. DOI: [10.1103/PhysRev.135.A390](https://doi.org/10.1103/PhysRev.135.A390)

[65] Shafranov, V.D. (1958). On magnetohydrodynamical equilibrium configurations. *Sov. Phys. JETP* 6, 545–554. Russian original: *Zh. Eksp. Teor. Fiz.* 33, 710–722 (1957). JETP: [e_006_03_0545](https://www.jetp.ras.ru/cgi-bin/dn/e_006_03_0545.pdf)

[66] Wooding, E.R. (1963). Ball lightning. *Nature* 199, 272–273. DOI: [10.1038/199272a0](https://doi.org/10.1038/199272a0)

[67] Seward, C. (2014). Ball lightning events explained as self-stable spinning high-density plasma toroids or atmospheric spheromaks. *IEEE Access* 2, 153–159. DOI: [10.1109/ACCESS.2014.2308476](https://doi.org/10.1109/ACCESS.2014.2308476)

[68] Funaro, D. (2022). Ball lightning as plasma vortexes: a reinforcement of the conjecture. *Appl. Sci.* 12, 3451. DOI: [10.3390/app12073451](https://doi.org/10.3390/app12073451)

[69] Wu, H.-M. & Chen, Y. (1989). Magnetohydrodynamic equilibrium of plasma ball lightning. *Phys. Fluids B* 1, 1753–1755. DOI: [10.1063/1.858903](https://doi.org/10.1063/1.858903)

[70] Kaiser, R. & Lortz, D. (1995). Ball lightning as an example of a magnetohydrodynamic equilibrium. *Phys. Rev. E* 52, 3034–3044. DOI: [10.1103/PhysRevE.52.3034](https://doi.org/10.1103/PhysRevE.52.3034)

[71] Cameron, R.P. (2018). Monochromatic knots and other unusual electromagnetic disturbances: light localised in 3D. *J. Phys. Commun.* 2, 015024. DOI: [10.1088/2399-6528/aa9761](https://doi.org/10.1088/2399-6528/aa9761)

[72] Cameron, R.P., Löffler, W. & Stephan, K.D. (2021). Theoretical proposal for the experimental realisation of a monochromatic electromagnetic knot. *J. Opt.* 23, 064006. DOI: [10.1088/2040-8986/abfc33](https://doi.org/10.1088/2040-8986/abfc33)

[73] Valverde, A.M. et al. (2020). Numerical simulation of knotted solutions for Maxwell equations. *Phys. Rev. E* 101, 063305. DOI: [10.1103/PhysRevE.101.063305](https://doi.org/10.1103/PhysRevE.101.063305)

[74] Bode, B. (2026). Totally tangential C-links and electromagnetic knots. *Topology and its Applications* 384, 109803. DOI: [10.1016/j.topol.2026.109803](https://doi.org/10.1016/j.topol.2026.109803)

[75] Alexeff, I. & Rader, M. (1995). Possible precursors of ball lightning – observation of closed loops in high-voltage discharges. *Fusion Technology* 27, 271–273. DOI: [10.13182/FST95-A30389](https://doi.org/10.13182/FST95-A30389)

### v0.9.3 新增

[76] Garrett, A.J.M. (2001). Comment on "A model of ball lightning as a magnetic knot with linked streamers" by A. F. Rañada et al. *J. Geophys. Res. Atmos.* 106, 2977. DOI: [10.1029/2000JD900233](https://doi.org/10.1029/2000JD900233)

[77] Vlasov, A.N. (1990). Possible formation of a toroidal current layer during a spark discharge. *Sov. Phys. JETP* 70, 259–262. Russian original: *Zh. Eksp. Teor. Fiz.* 97, 468–475. JETP: [e_070_02_0259](https://jetp.ras.ru/cgi-bin/dn/e_070_02_0259.pdf)
