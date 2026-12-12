# **BIỂU MẪU 05: KẾ HOẠCH PHÂN TÍCH THỐNG KÊ (STATISTICAL ANALYSIS PLAN — SAP)**

**Đề tài:** Đánh giá Định lượng Các Yếu tố Lý hóa và Vận hành Quyết định Hiệu quả Bất hoạt Vi sinh vật của Nước Hoạt hóa Plasma (PAW): Phân tích Thứ cấp và Hồi quy Kiểm duyệt từ 22 Nghiên cứu Thực nghiệm Độc lập  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*) — Đại học Bách khoa Hà Nội (HUST, 2026)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Nhóm sinh viên thực hiện:** Phạm Trường Giang (MSSV: `202414495`) • Nguyễn Tiến Lộc (MSSV: `202414537`)  
**Phiên bản đóng băng trước kiểm định (Pre-analysis Freeze):** `SAP-v1.0` (`random_seed = 42`, mức ý nghĩa hai phía $\alpha = 0.05$)

---

> [!IMPORTANT]
> **Cam kết Tiền định Chống P-hacking (Pre-specification & Anti-P-Hacking Statement):**  
> Toàn bộ định nghĩa biến số, quy tắc rút gọn 1 đại diện chuẩn/nghiên cứu để khử lặp giả (*anti-pseudoreplication*), tiêu chí phân tầng nền mẫu, hệ phương pháp kiểm định 2 tầng, ngưỡng chẩn đoán giả định và 6 kịch bản phân tích độ nhạy trong tài liệu này được khóa cứng **trước khi** đọc giá trị $p$ của mô hình chính thức trong notebook [`notebooks/03_inference_and_tobit.ipynb`](../notebooks/03_inference_and_tobit.ipynb). Không thực hiện chọn lọc hậu nghiệm (*cherry-picking*) dòng thí nghiệm có lợi hoặc loại bỏ điểm ngoại lai thực nghiệm hợp lệ.

---

## **1. Định nghĩa Hệ thống Biến số Tiền định (Pre-specified Variable Definitions)**

Để giải quyết đồng thời bài toán tổng hợp bằng chứng liên nghiên cứu (*inter-study synthesis*, Tầng 1: $N = 22$ bài báo độc lập rút trích từ 120 điều kiện PAW đơn thuần) và cơ chế vận hành hóa lý nội bài (*intra-study factorial analysis*, Tầng 2: `P02`, `P05`, `P10`), toàn bộ biến số được phân tách rạch ròi theo vai trò nhân quả – thống kê và đồng bộ 100% tên cột với [`data/DATA_DICTIONARY.md`](../data/DATA_DICTIONARY.md).

### **1.1. Biến phụ thuộc / Biến kết cục (Outcomes — $Y$)**

| Tên cột chuẩn (Schema) | Ký hiệu toán học | Kiểu dữ liệu & Đơn vị | Định nghĩa Y sinh / Vi sinh & Quy tắc mã hóa tiền định |
| :--- | :---: | :--- | :--- |
| `log10_reduction` | $Y_i$ | Continuous ($\log_{10}\text{ CFU/mL}$ hoặc $\log_{10}\text{ CFU/g}$) | **Biến kết cục chính:** Độ giảm mật độ vi sinh vật sống sau xử lý PAW đơn thuần so với nhóm đối chứng nền: $Y_i = \log_{10}(N_{0,i} / N_{t,i})$. Giá trị $1.0,\ 2.0,\ 3.0,\ 6.0\ \log_{10}$ tương ứng hiệu suất bất hoạt $90\%,\ 99\%,\ 99.9\%,\ 99.9999\%$. Nếu bài báo chỉ công bố phần trăm giảm $P\%$ hợp lệ ($P < 100\%$), quy đổi chính xác $Y = -\log_{10}(1 - P/100)$. Với bài chạm ngưỡng phát hiện (LOD), `log10_reduction` lưu cận dưới quan sát được ($c_i = 4.00$ tại `P15` [10]; $c_i = 6.00$ tại `P21` [12]). |
| `censored_right` & `event_observed` | $C_i \in \{0, 1\}$ và $\delta_i = 1 - C_i$ | Nominal / Binary (Không đơn vị) | **Chỉ báo kiểm duyệt phải ngưỡng phát hiện (Right-Censoring / LOD Indicator):** `censored_right = 1` khi vi sinh vật sống sót sau xử lý giảm xuống dưới giới hạn đếm khuẩn lạc ("ND" — *Not Detected*, báo cáo dạng $Y_i^* \ge c_i$ hoặc $Y_i^* > c_i$, gồm 2 nghiên cứu `P15` $\ge 4.0$ và `P21` $> 6.0$). `censored_right = 0` cho 20 nghiên cứu có giá trị giảm $\log_{10}\text{ CFU}$ xác định chính xác. Trong biểu diễn sống còn vượt ngưỡng (*exceedance survival*), cột `event_observed` lưu chỉ báo sự kiện chính xác $\delta_i = 1 - C_i$ (`1` cho 20 bài chính xác; `0` cho 2 bài bị chặn phải). **Tuyệt đối không gán "ND" bằng $0\text{ CFU}$** để tránh ngụy tạo mức giảm logarit tùy thuộc mật độ cấy ban đầu. |
| `achieved_3log` | $M_i = \mathbb{I}(Y_i^* \ge 3.0)$ | Binary ($\{0, 1\}$) | **Biến kết cục phân loại thứ cấp (Ngưỡng khử nhiễm thực tiễn):** Nhận giá trị `1` nếu hiệu lực bất hoạt thực tế đạt mốc khử nhiễm thực phẩm có ý nghĩa thực hành $\ge 3.0\ \log_{10}\text{ CFU}$ ($\ge 99.9\%$ vi sinh vật bị tiêu diệt); nhận giá trị `0` nếu $< 3.0\ \log_{10}$. Biến này xác định chính xác trên **toàn bộ $N = 22$ nghiên cứu** mà không chịu sai số cắt cụt vì cả hai nghiên cứu chạm trần LOD (`P15` $\ge 4.0$, `P21` $> 6.0$) chắc chắn thỏa mãn $Y_i^* \ge 3.0$. |

### **1.2. Biến độc lập chính cấp nghiên cứu (Primary Study-Level Predictors — $X$)**

| Tên cột chuẩn (Schema) | Ký hiệu | Kiểu dữ liệu & Miền giá trị | Định nghĩa Phân nhóm So sánh & Cơ sở Công nghệ Plasma |
| :--- | :---: | :--- | :--- |
| `matrix_group` (và biến giả `is_solid_offsite`) | $G_i \in \{0, 1\}$ | Nominal / Binary (`liquid_or_insitu` $= 0$ vs `solid_offsite` $= 1$) | **Biến phơi nhiễm/nền mẫu chính (Mục tiêu 1 & 2, cân bằng 11 vs 11 bài):**<br>• **Nhóm 1 — Huyền phù lỏng / Rửa tại chỗ (`liquid_or_insitu`, $G_i = 0$, $n = 11$ toàn kho; $n = 9$ không bị chặn):** Gồm 9 nghiên cứu huyền phù vi sinh tự do trong ống nghiệm (`P01`, `P04`, `P08`, `P11`, `P14`, `P15`, `P20`, `P21`, `P26`) và 2 nghiên cứu rửa vỏ trứng ngay trong bồn đang phóng điện plasma liên tục *in-situ* (`P05`, `P10`), nơi các gốc hoạt tính sống ngắn (short-lived RONS: $\cdot\text{OH}$, $\text{ONOOH}$, $\text{O}_2^{\cdot-}$) được tái cấp liên tục.<br>• **Nhóm 2 — Thực phẩm rắn xử lý bằng PAW tạo sẵn (`solid_offsite`, $G_i = 1$, $n = 11$ toàn kho & không bị chặn):** Đem dung dịch PAW điều chế sẵn (*off-site / pre-generated*) ngâm rửa nền thực phẩm rắn có protein, lipid hoặc cấu trúc vi mô che chắn (`P02`, `P06`, `P24`, `P27`, `P28`, `P29`, `P30`, `P33`, `P35`, `P37`, `P38`). |
| `stratum` (và tiểu phân nhóm `food_submatrix`) | $S_i \in \{\text{1a}, \text{1b}, \text{1c}\}$ | Ordinal / Nominal (3 phân tầng chính) | **Biến phân tầng 3 mức nền mẫu – chế độ phóng điện:**<br>• **Tầng 1a (`liquid_suspension`):** Huyền phù vi sinh lỏng ($n = 9$ toàn kho; $n = 7$ không bị chặn + 2 bài cận LOD `P15`, `P21`).<br>• **Tầng 1b (`egg_insitu`):** Bề mặt vỏ trứng trơn rửa phóng điện tại chỗ *in-situ* ($n = 2$: `P05`, `P10`).<br>• **Tầng 1c (`solid_offsite`):** Thực phẩm rắn xử lý PAW tạo sẵn ($n = 11$), được chia tiếp trong cột `food_submatrix` thành 3 tiểu phân nhóm sinh học: mô động vật giàu đạm/lipid (`animal_protein_lipid`, $n = 3$: thịt gà `P02`, cá chép `P33`, tôm thẻ `P35`), nông sản thô mang hệ vi sinh tự nhiên/màng sinh học (`natural_microbiota_produce`, $n = 6$: rau bina `P06`, váng đậu `P24`, rau mầm `P27`, giá đỗ `P29`, dâu tây `P37`, khoai tây cắt tươi `P38`), và nông sản bề mặt trơn gây nhiễm nhân tạo (`artificial_smooth_produce`, $n = 2$: dâu tây `P28`, xà lách `P30`). |

### **1.3. Biến gây nhiễu / Đồng biến cấp nghiên cứu (Study-Level Confounders — $Z$)**

Trong tổng hợp dữ liệu thứ cấp quan sát (không phân ngẫu nhiên giữa các phòng thí nghiệm), sự suy giảm hiệu lực trên thực phẩm rắn có nguy cơ bị nhiễu nếu các nghiên cứu thực phẩm rắn dùng PAW ít axit hơn hoặc thời gian ngâm rửa ngắn hơn nhóm ống nghiệm. Ba biến nhiễu cốt lõi được tiền định kiểm soát gồm:

1. **`pH` ($Z_{1,i}$, Continuous, thang đo pH $[1.80, 7.50]$):** Độ axit của PAW tại thời điểm tiếp xúc mẫu. Quyết định cân bằng proton hóa $\text{NO}_2^- + \text{H}_2\text{O}_2 + \text{H}^+ \rightarrow \text{ONOOH} + \text{H}_2\text{O}$ (ngưỡng pH tới hạn sinh peroxynitrous acid thường quanh $\text{pH} \approx 3.3\text{–}3.5$). Ghi chú kiểm toán: Nghiên cứu `P05` [4] báo cáo pH tham chiếu chuyển bảng từ Bảng 1 (`ph_transferred_flag = 1`) nên được kiểm tra độ nhạy loại trừ (`N = 15`, Kịch bản S5).
2. **`contact_time_min` ($Z_{2,i}$, Continuous, đơn vị: phút $[0.50, 60.0]$):** Thời gian vi sinh vật hoặc bề mặt thực phẩm tiếp xúc trực tiếp với PAW (quy đổi đồng nhất từ giây/giờ sang phút). Trong tệp [`data/processed/paw_study_level.csv`](../data/processed/paw_study_level.csv) ($N = 22$), có **16 nghiên cứu** (`in_multivariate_16 = 1`) báo cáo đầy đủ đồng thời cả `pH` và `contact_time_min` (9 bài Nhóm 1 gồm 2 bài LOD `P15`, `P21` và 7 bài Nhóm 2: `P06`, `P27`, `P28`, `P29`, `P30`, `P37`, `P38`), tạo thành tập phân tích đa biến Mục tiêu 2.
3. **`control_type` ($Z_{3,i}$, Nominal: `{water_or_pbs, water_unreported_15m, untreated_raw}`):** Loại mẫu đối chứng dùng để tính $Y_i = \log_{10}(N_{\text{control}} / N_{\text{PAW}})$. Nhóm đối chứng nước vô trùng/PBS tách riêng hiệu lực hóa lý thuần của RONS khỏi tác động rửa trôi cơ học của dòng nước (được mã hóa bằng hai cờ tiền định `in_water_pbs_7v6 = 1` cho $N = 13$ gồm `P28`, và `in_water_pbs_7v5 = 1` cho $N = 12$ nghiêm ngặt khi tách `P28`), trong khi `untreated_raw` đo tổng hiệu lực gộp. Biến này được kiểm soát chuyên biệt qua hai kịch bản phân tích phân nhóm tiền định (Kịch bản S4a & S4b).

### **1.4. Hệ thống Biến số Thực nghiệm & Lý hóa Nội bài (Tier-2 Within-Study Factors)**

| Mã bài & Nguồn | Thiết kế Thực nghiệm Gốc | Cỡ mẫu sạch | Biến độc lập / Nhân tố nội bài (Predictors & Blocking Factors) |
| :--- | :--- | :---: | :--- |
| **`P02`** ([2] Royintarat et al., 2020)<br>`p02_l9_clean_36cells.csv` | Thiết kế trực giao Taguchi $L_9$ lặp trên $2 \times 2$ tổ hợp sinh học (thịt gà) | $N = 36$ ô sạch ($k = 18$ khối ghép cặp; đã loại 8 ô `is_printing_duplicate_drop = 1` từ `p02_l9_raw_44cells.csv`) | • `temperature_c` (Continuous, °C: `{4.0, 25.0, 40.0}`)<br>• `contact_time_min` (Continuous, phút: `{30.0, 45.0, 60.0}`)<br>• `thickness_mm` (Continuous, mm: độ dày lát cắt `{2.0, 3.0, 4.0}`)<br>• `bacteria_species` (`{E_coli, S_aureus}`) & biến giả `is_ecoli`<br>• `tissue_type` (`{rough_skin, muscle}`) & biến giả `is_rough_skin`<br>• `block_id` ($1\dots 18$, khối ghép cặp loài) & `tissue_pair_block` ($1\dots 18$, khối ghép cặp mô) |
| **`P05`** ([4] Lin et al., 2019)<br>`p05_insitu_shell_eggs_4times.csv` & `p05_suspension_storage_8rows.csv` | Thí nghiệm đơn nhân tố thời gian rửa vỏ trứng *in-situ* & theo dõi bảo quản 24h | 4 mốc thời gian (`n_eggs_primary = 6`, bảo thủ `n_eggs_conservative = 3`); $k = 8$ cấu hình bảo quản | • `wash_time_sec` (Ordinal, giây: `{30, 60, 90, 120}`), `mean_surviving_log10`, `sd_log10`, `mean_log10_vs_unwashed`, `log10_vs_water_60s`, `tukey_group`<br>• Chuỗi bảo quản ($k = 8$): `power_w` (`{40, 50, 60}` W), `activation_time_min`, `storage_hours` (`{0, 24}` h), `orp_mv` ($\text{mV}$), `pH` |
| **`P10`** ([7] Lin et al., 2020)<br>`p10_factorial_24cells.csv` & `p10_2jet_physicochem_15rows.csv` | Thiết kế giai thừa cân bằng có chặn khối 2 nhân tố trên vỏ trứng *in-situ* + đo phổ RONS | $N = 24$ ô giai thừa ($k = 12$ cặp `pair_id`); $k = 15$ cấu hình 2 đầu phun đủ RONS | • `num_jets` (`{1, 2}` đầu phun) $\times$ `water_volume_ml` (`{250, 500, 750, 1000}` mL), `time_block` (`{30, 60, 90}` s), `air_flow_slm` (`{6.0, 10.0}` slm)<br>• Biến lý hóa RONS ($k = 15$): `h2o2_mg_l` ($\text{H}_2\text{O}_2$, mg/L), `no2_mg_l` ($\text{NO}_2^-$, mg/L), `no3_mg_l` ($\text{NO}_3^-$, mg/L), `o3_mg_l` ($\text{O}_3$, mg/L), `orp_mv` (mV), `pH`, `contact_time_min` (phút) |

### **1.5. Quy tắc Tiền định Chống Lặp giả (Anti-Pseudoreplication Aggregation Rule)**

Kho dữ liệu chi tiết gồm 120 dòng điều kiện PAW đơn thuần phân bố rất không đều giữa các bài báo (ví dụ riêng `P02` có 36 dòng, `P10` có 27 dòng, trong khi một số bài chỉ có 1–3 dòng). Nếu gộp trực tiếp 120 dòng vào kiểm định $t$-test hoặc hồi quy cấp kho, giả định độc lập $\text{Cov}(\varepsilon_{ij}, \varepsilon_{ij'}) = 0$ bị phá vỡ hoàn toàn, làm thổi phồng bậc tự do và bóp méo trọng số về phía bài nhiều dòng. Do đó, ở **Tầng 1**, mỗi nghiên cứu $i \in \{1,\dots,22\}$ chỉ đóng góp **đúng 1 quan sát đại diện chuẩn** theo thứ tự ưu tiên khách quan:
1. Chỉ xét nhánh **PAW vật lý đơn thuần mới điều chế** (loại bỏ nhánh lưu trữ dài ngày, nhánh phối hợp siêu âm/PEF/chitosan/phage hoặc dung dịch $\text{H}_2\text{O}_2$ mô phỏng hóa học tại `P08`).
2. Ưu tiên nhánh sử dụng **đối chứng rửa nước vô trùng / PBS** khi bài báo công bố đồng thời cả hai loại đối chứng.
3. Chọn **cấu hình vận hành trung tâm hoặc cấu hình tối ưu chuẩn** do chính nhóm tác giả gốc xác lập làm kết luận chính (đồng thời khóa trước Kịch bản độ nhạy S2 và S3 hoán đổi đại diện tại 4 và 6 bài đa điều kiện để chứng minh kết luận không phụ thuộc vào lựa chọn đại diện).

---

## **2. Kiến trúc Phương pháp Thống kê 2 Tầng & Giả định Toán học (Statistical Methods & Explicit Mathematical Assumptions)**

```mermaid
flowchart TD
    A["Kho dữ liệu sạch: 22 Nghiên cứu độc lập (120 điều kiện PAW đơn thuần)"] --> B["Tầng 1: Phân tích Liên nghiên cứu (1 đại diện/bài, chống lặp giả)"]
    A --> C["Tầng 2: Phân tích Cơ chế Nội bài (Thiết kế yếu tố/ghép khối)"]

    B --> B1["Tập liên tục không bị chặn LOD (N = 20: 9 Lỏng/Tại chỗ vs 11 Rắn)"]
    B --> B2["Tập toàn kho bảo toàn 2 bài chặn phải LOD (N = 22: 11 vs 11)"]
    B --> B3["Tập đủ đồng biến pH & Thời gian (N = 16 gồm 2 LOD; N = 14 bỏ LOD)"]

    B1 --> D1["Kiểm định giả định: Shapiro-Wilk (W) & Levene (trung vị)"]
    D1 --> E1["Song hành Tham số & Phi tham số: Welch's t-test (Cohen's d) + Mann-Whitney U (r_rb)<br/>3 Tầng (1a/1b/1c): Kruskal-Wallis H + Hậu kiểm Holm"]

    B2 --> E2["Vượt ngưỡng sống còn: Kaplan-Meier + Log-Rank + Peto-Prentice (hoán vị)<br/>Phân loại mốc >= 3.0 log10: Fisher's Exact + Pearson Chi-square (E_min = 5.00)"]

    B3 --> E3["Hồi quy kiểm duyệt phải: Gaussian Tobit MLE (N = 16, LR Chi2, Wald z)<br/>Đối chứng cắt cụt: OLS (N = 14) + Sai số chuẩn vững HC3 + VIF + BP + LOSO 16/14 vòng"]

    C --> C1["P02 (Thịt gà L9, N = 36, k = 18 khối): Paired t + Wilcoxon + OLS trực giao 5 biến (Clustered SE)"]
    C --> C2["P05 (Vỏ trứng tại chỗ): Summary One-Way ANOVA (n = 6 & bảo thủ n = 3) + Tương quan ORP (k = 8)"]
    C --> C3["P10 (Vỏ trứng đa đầu phun): Paired (k = 12) + Balanced 2-Way Blocked ANOVA (N = 24) + OLS RONS (k = 15, HC3)"]
```

### **2.1. Kiểm định Giả định Phân phối Chuẩn & Đồng nhất Phương sai**

* **Kiểm định chuẩn Shapiro–Wilk:** Đánh giá giả thuyết $H_0: Y \sim \mathcal{N}(\mu, \sigma^2)$ cho từng phân nhóm (khi $n_g \ge 3$) và cho phần dư hồi quy $\hat{e}_i$:
  $$W = \frac{\left(\sum_{i=1}^{n} a_i y_{(i)}\right)^2}{\sum_{i=1}^{n} (y_i - \bar{y})^2}$$
  với $y_{(1)} \le \dots \le y_{(n)}$ là thống kê thứ tự và $\mathbf{a}$ dẫn xuất từ ma trận hiệp phương sai kỳ vọng của thống kê thứ tự chuẩn chuẩn hóa. Ngưỡng không bác bỏ giả định chuẩn: $p_{\text{SW}} \ge 0.05$. (Ghi chú: Tầng 1b vỏ trứng tại chỗ có $n = 2$ nên không áp dụng Shapiro–Wilk riêng lẻ và bắt buộc dùng kiểm định phi tham số khi tách 3 tầng).
* **Kiểm định đồng nhất phương sai Levene đặt tâm tại trung vị (Brown–Forsythe):** Kiểm định $H_0: \sigma_1^2 = \sigma_2^2$ thông qua thống kê $F$ trên độ lệch tuyệt đối quanh trung vị nhóm $z_{gi} = |y_{gi} - \tilde{y}_g|$, giúp kháng nhiễu tốt hơn kiểm định Bartlett khi cỡ mẫu nhỏ ($n_1 = 9, n_2 = 11$).

### **2.2. Kiểm định So sánh 2 Nhóm Độc lập & Ghép cặp Theo Khối**

1. **Welch's Unequal-Variance $t$-test ($N = 20$: $n_1 = 9$ vs $n_2 = 11$):** Được chọn làm kiểm định tham số mặc định thay cho Student's $t$-test gộp phương sai để không phụ thuộc vào giả định $\sigma_1^2 = \sigma_2^2$:
   $$t_W = \frac{\bar{Y}_1 - \bar{Y}_2}{\sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}}, \qquad \nu_{\text{Welch}} = \frac{\left(\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}\right)^2}{\frac{(s_1^2 / n_1)^2}{n_1 - 1} + \frac{(s_2^2 / n_2)^2}{n_2 - 1}}$$
   Kích thước hiệu ứng chuẩn hóa báo cáo bằng **Cohen's $d$**:
   $$d = \frac{\bar{Y}_1 - \bar{Y}_2}{s_p}, \qquad s_p = \sqrt{\frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}}$$
   kèm khoảng tin cậy $95\%$ giải tích theo phân phối $t(\nu_{\text{Welch}})$ và khoảng tin cậy $95\%$ Bootstrap phi tham số ($B = 10{,}000$ lần lấy mẫu có hoàn lại phân tầng theo nhóm với `random_seed = 42`).
2. **Kiểm định hạng Mann–Whitney $U$ (Wilcoxon Rank-Sum, $N = 20$):** Chạy song hành bắt buộc để bảo vệ kết luận trước mọi sai lệch phân phối ở cỡ mẫu nhỏ. Kiểm định sự dịch chuyển phân phối $P(Y_1 > Y_2) \ne 0.5$ với thống kê $U_1 = R_1 - \frac{n_1(n_1 + 1)}{2}$ (hiệu chỉnh đồng hạng *tie correction*) và báo cáo **tương quan nhị phân hạng (rank-biserial correlation)**:
   $$r_{\text{rb}} = \frac{2U_1}{n_1 n_2} - 1 \in [-1, 1]$$
3. **Kiểm định Ghép cặp Theo Khối Nội bài (`P02` $k = 18$ khối; `P10` $k = 12$ khối):** Với hiệu số nội khối $D_j = Y_{A,j} - Y_{B,j}$ ($j = 1,\dots,k$) khử hoàn toàn biến thiên nền giữa các cấu hình nhiệt độ/thời gian/thể tích:
   * **Paired Student's $t$-test:** $t = \frac{\bar{D}}{s_D / \sqrt{k}} \sim t_{k-1}$ (giả định $D_j$ độc lập giữa các khối và xấp xỉ chuẩn).
   * **Wilcoxon Signed-Rank Test:** $W^+ = \sum_{j: D_j > 0} \text{rank}(|D_j|)$, kiểm định phi tham số đối xứng quanh trung vị $0$ không cần giả định chuẩn của $D_j$.

### **2.3. Kiểm định Đa nhóm ($\ge 3$ Nhóm) & Phân tích Phương sai Giai thừa Nội bài**

1. **Kruskal–Wallis $H$ Test + Hậu kiểm Holm (3 Tầng nền mẫu trên $N = 20$ và $N = 22$):** Do Tầng 1b (vỏ trứng rửa tại chỗ) chỉ có $n_{1b} = 2$ bài (`P05`, `P10`), ANOVA tham số 3 nhóm không đảm bảo ước lượng phương sai nội nhóm cho Tầng 1b. SAP chỉ định trước kiểm định phi tham số Kruskal–Wallis:
   $$H = \frac{12}{N(N + 1)} \sum_{g=1}^{3} \frac{R_g^2}{n_g} - 3(N + 1) \quad (\text{hiệu chỉnh hệ số đồng hạng } C_{\text{ties}})$$
   kèm kích thước hiệu ứng thứ bậc $\varepsilon^2 = \frac{H}{(N^2 - 1)/(N + 1)}$ và so sánh cặp hậu kiểm Mann–Whitney hiệu chỉnh đa kiểm định theo quy trình bậc thang **Holm–Bonferroni** ($p_{(m)}^{\text{Holm}} = \min\{1,\ \max_{j \le m} (K - j + 1)p_{(j)}\}$ với $K = 3$ cặp) nhằm kiểm soát chặt tỷ lệ sai lầm loại I gia đình ($\text{FWER} \le 0.05$) mà ít bảo thủ hơn Bonferroni cổ điển.
2. **Summary One-Way ANOVA từ Thống kê Tóm tắt (`P05`, 4 mốc thời gian rửa vỏ trứng $30, 60, 90, 120\text{ s}$):** Khi bài báo gốc công bố $\bar{y}_g \pm s_g$ trên $G = 4$ mốc thời gian:
   $$SS_{\text{between}} = \sum_{g=1}^{G} n_g (\bar{y}_g - \bar{y}_{\cdot})^2, \qquad SS_{\text{within}} = \sum_{g=1}^{G} (n_g - 1)s_g^2, \qquad F = \frac{SS_{\text{between}} / (G - 1)}{SS_{\text{within}} / (N - G)} \sim F_{G-1,\ N-G}$$
   Để phòng ngừa rủi ro bài gốc báo cáo gộp số lần cấy đúp đĩa thạch với số trứng độc lập, SAP tiền định chạy đồng thời ở **$n_g = 6$** ($\text{df} = 3, 20$) và **kịch bản bảo thủ $n_g = 3$** ($\text{df} = 3, 8$).
3. **Balanced Two-Way Blocked ANOVA (`P10`, $N = 24$ ô giai thừa):** Mô hình tuyến tính tổng quát tách đồng thời hiệu ứng chính của số đầu phun $\alpha_i$ ($i \in \{1, 2\}$), thể tích nước $\beta_j$ ($j \in \{250, 500, 750, 1000\text{ mL}\}$), **tương tác $\text{jets} \times \text{volume}$** $(\alpha\beta)_{ij}$ và hiệu ứng khối thời gian xử lý $\gamma_k$ ($k \in \{1, 2, 3\}$, $\text{df}_{\text{block}} = 2$, $\text{df}_{\text{error}} = 14$):
   $$Y_{ijk} = \mu + \alpha_i + \beta_j + (\alpha\beta)_{ij} + \gamma_k + \varepsilon_{ijk}, \qquad \varepsilon_{ijk} \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \sigma^2)$$
   Cỡ ảnh hưởng từng nhân tố định lượng bằng **Partial Eta-Squared**: $\eta_p^2 = \frac{SS_{\text{effect}}}{SS_{\text{effect}} + SS_{\text{error}}}$. Nếu tương tác $(\alpha\beta)_{ij}$ có ý nghĩa ($p < 0.05$), bắt buộc phân rã hiệu ứng đơn giản (*simple main effects*) của thể tích nước riêng biệt bên trong từng chế độ 1 đầu phun và 2 đầu phun.

### **2.4. Phân tích Bảng chéo Phân loại Ngưỡng Thực tiễn ($\ge 3.0\ \log_{10}$, $N = 22$)**

Trên bảng ngẫu nhiên $2 \times 2$ giữa `matrix_group` ($11\text{ vs }11$) và `achieved_3log` ($\ge 3.0\ \log_{10}$ vs $< 3.0\ \log_{10}$):
* **Kiểm định chính xác Fisher hai phía (Two-sided Fisher's Exact Test):** Dựa trên phân phối siêu bội chính xác dưới $H_0$ cố định tổng biên $(r_1, r_2, c_1, c_2)$:
  $$P(A = a) = \frac{\binom{r_1}{a}\binom{r_2}{c_1 - a}}{\binom{N}{c_1}}, \qquad p_{\text{Fisher}} = \sum_{x: P(A=x) \le P(A=a_{\text{obs}})} P(A = x)$$
  Đây là kiểm định chính thức vì không phụ thuộc xấp xỉ tiệm cận ở $N = 22$.
* **Kiểm định Pearson's $\chi^2$ không hiệu chỉnh Yates + Kiểm tra Quy tắc Cochran:** Chỉ báo cáo song hành $\chi^2 = \sum \frac{(O_{rc} - E_{rc})^2}{E_{rc}}$ sau khi kiểm chứng tần số kỳ vọng ô nhỏ nhất $E_{\min} = \frac{\min(r_1, r_2) \times \min(c_1, c_2)}{N}$. Với $r_1 = r_2 = 11$ và tổng cột $(12, 10)$, tần số kỳ vọng nhỏ nhất đạt **đúng $E_{\min} = \frac{11 \times 10}{22} = 5.00 \ge 5.0$**, thỏa mãn chặt quy tắc Cochran! Độ mạnh liên kết đo bằng **Cramér's $V = \sqrt{\chi^2 / N}$** và **Tỷ số chênh (Odds Ratio — OR)** kèm khoảng tin cậy $95\%$.
* **Phân định Rạch ròi Thống kê Thăm dò Cấp Điều kiện ($N = 117$ và $N = 68$):** Bảng chéo trên toàn bộ 117 điều kiện có biến giải thích (sau khi tách 2 dòng lưu trữ thiếu bảng $X$ ở `P01` và 1 dòng cận không xác định mốc) hoặc 68 điều kiện có pH đo trực tiếp (loại pH chuyển bảng `P05`) được tiền định gắn nhãn **thống kê mô tả thăm dò (exploratory, unadjusted for clustering)**, tuyệt đối không dùng làm bằng chứng suy luận chính thức thay cho cấp nghiên cứu $N = 22$.

### **2.5. Phân tích Sống còn Vượt ngưỡng Dữ liệu Bị chặn Phải (Exceedance Survival Analysis, $N = 22$)**

Xem mức giảm mật độ vi sinh tiềm ẩn $Y_i^* \ge 0$ như biến "ngưỡng hiệu lực đạt tới" (*threshold-to-event*, tương tự thời gian sống còn), trong đó hàm vượt ngưỡng $S(y) = P(Y^* > y)$ biểu diễn xác suất một nghiên cứu đạt hiệu lực khử khuẩn vượt quá $y\ \log_{10}\text{ CFU}$:
* Tại 20 bài không bị chặn, mức giảm dừng chính xác tại $Y_i$ (sự kiện kết thúc $\delta_i = 1$).
* Tại 2 bài chạm trần LOD (`P15` $\ge 4.0$, `P21` $> 6.0$), hiệu lực thực $Y_i^* \ge c_i$ bị **kiểm duyệt phải (right-censored, $\delta_i = 0$)** tại mốc $c_i$.
* **Ước lượng Kaplan–Meier:** $\hat{S}(y) = \prod_{y_{(m)} \le y} \left(1 - \frac{d_m}{n_m}\right)$, với $n_m$ là số nghiên cứu có hiệu lực đạt ít nhất $y_{(m)}$ (*at risk of exceeding*) và $d_m$ là số bài dừng chính xác tại $y_{(m)}$.
* **Kiểm định Log-Rank (Mantel–Cox)** đánh trọng số đều dọc toàn dải $\log_{10}$, kết hợp **kiểm định Peto–Prentice hoán vị chính xác/Monte Carlo** ($10{,}000$ phép hoán vị, `random_seed = 42`) đánh trọng số theo hàm sống còn gộp $\tilde{S}(y)$ để đảm bảo giá trị $p$ vững ngay cả khi tỷ số nguy cơ (*hazard ratio*) không hằng định và cỡ mẫu $N = 22$.

### **2.6. Mô hình Hồi quy Kiểm duyệt Phải Gaussian Tobit MLE ($N = 16$) Đối chiếu OLS + HC3 ($N = 14$)**

Để kiểm định Mục tiêu 2 (tác động độc lập của nền thực phẩm rắn tạo sẵn sau khi giữ cố định độ axit `pH` và thời gian tiếp xúc `contact_time_min`), SAP thiết lập mô hình biến tiềm ẩn **Right-Censored Gaussian Tobit** ước lượng bằng Hợp lý Cực đại (**MLE**):

$$Y_i^* = \beta_0 + \beta_{\text{rắn}}\,\text{Solid}_i + \beta_{\text{pH}}\,\text{pH}_i + \beta_{t}\,\text{Time}_i + \varepsilon_i, \qquad \varepsilon_i \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \sigma^2)$$

Quy tắc quan sát dưới ngưỡng phát hiện đĩa thạch $c_i$:
$$Y_i = \begin{cases} Y_i^* & \text{nếu } C_i = 0 \text{ (không bị chặn, } i \in \mathcal{U}, |\mathcal{U}| = 14\text{)} \\ c_i & \text{nếu } C_i = 1 \text{ (bị chặn phải } Y_i^* \ge c_i, i \in \mathcal{C} = \{\text{P15}, \text{P21}\}, |\mathcal{C}| = 2\text{)} \end{cases}$$

Hàm log-hợp lý (*log-likelihood*) chính xác được tối ưu hóa đồng thời theo $(\boldsymbol{\beta}, \ln \sigma)$:
$$\ell(\boldsymbol{\beta}, \sigma) = \sum_{i \in \mathcal{U}} \left[ -\ln\sigma + \ln\phi\!\left(\frac{Y_i - \mathbf{x}_i^\top\boldsymbol{\beta}}{\sigma}\right) \right] + \sum_{i \in \mathcal{C}} \ln\!\left[ 1 - \Phi\!\left(\frac{c_i - \mathbf{x}_i^\top\boldsymbol{\beta}}{\sigma}\right) \right]$$
trong đó $\phi(\cdot)$ và $\Phi(\cdot)$ là hàm mật độ và hàm phân phối tích lũy chuẩn tắc.
* **Kiểm định ý nghĩa mô hình & tham số:** Kiểm định Tỷ số Hợp lý tổng thể $\text{LR }\chi^2(3) = 2\big[\ell(\hat{\boldsymbol{\beta}}, \hat{\sigma}) - \ell(\hat{\beta}_0, \hat{\sigma}_0)\big] \sim \chi^2_3$ và kiểm định Wald hai phía $z_j = \hat{\beta}_j / \text{SE}(\hat{\beta}_j)$ từ ma trận thông tin Fisher nghịch đảo (Hessian âm của $\ell$). (Mô hình Tobit 2 nhóm đơn biến cũng được chạy trên toàn bộ $N = 22$ bài để đối chiếu trực tiếp với Log-Rank).
* **Mô hình Đối chứng OLS Cắt cụt ($N = 14, \text{df} = 10$) & Bộ Chẩn đoán Bắt buộc:** Chạy song song OLS trên 14 bài không bị chặn nhằm lượng hóa **độ lệch suy giảm do cắt cụt trần LOD (truncation attenuation bias)**, kèm 4 chẩn đoán bắt buộc (áp dụng cho cả OLS cấp bài $N=14$, OLS trực giao `P02` $N=36$ và OLS hóa lý `P10` $N=15$):
  1. **Sai số chuẩn vững MacKinnon–White HC3 ($\text{SE}_{\text{HC3}}$):** $\widehat{\text{Cov}}_{\text{HC3}}(\hat{\boldsymbol{\beta}}) = (\mathbf{X}^\top\mathbf{X})^{-1} \left(\sum_{i=1}^{n} \frac{\hat{e}_i^2}{(1 - h_{ii})^2} \mathbf{x}_i \mathbf{x}_i^\top\right) (\mathbf{X}^\top\mathbf{X})^{-1}$, trong đó $h_{ii}$ là phần tử đường chéo ma trận mũ $\mathbf{H}$. Hiệu chỉnh $(1 - h_{ii})^{-2}$ của HC3 khắc phục hiện tượng đánh giá thấp phương sai ở mẫu nhỏ ($N = 14\text{–}15$) vượt trội so với HC0/HC1. Riêng tại `P02` ($N = 36$ ô lồng trong 18 khối), báo cáo thêm **Cluster-Robust SE** theo 18 khối.
  2. **Nhân tử Phóng đại Phương sai (VIF):** $\text{VIF}_j = \frac{1}{1 - R_j^2}$. Quy ước tiền định: $\text{VIF}_j < 5.0$ là đa cộng tuyến chấp nhận được; nếu $\text{VIF}_j \ge 5.0$ (như $\text{VIF}_{\text{ORP}} = 5.33$ trong chuỗi bảo quản `P05` $k=8$), cảnh báo cộng tuyến hóa lý và không diễn giải tách rời hệ số riêng phần.
  3. **Tính chuẩn của phần dư:** Kiểm định Shapiro–Wilk trên $\hat{e}_i$ ($p \ge 0.05$).
  4. **Tính đồng nhất phương sai phần dư:** Kiểm định **Breusch–Pagan** hồi quy $\hat{e}_i^2$ theo $\mathbf{x}_i$ ($\text{LM} = n R_{\hat{e}^2}^2 \sim \chi^2_p$, $p \ge 0.05$).

---

## **3. Tính toán Cỡ mẫu, Lực Kiểm định & Cỡ Ảnh hưởng Phát hiện Tối thiểu (Sample Size & Statistical Power Analysis)**

Tất cả phép tính lực kiểm định ($1 - \beta$) và cỡ ảnh hưởng phát hiện tối thiểu (**MDES** — *Minimum Detectable Effect Size* tại mục tiêu chuẩn $1 - \beta = 0.80$, kiểm định hai phía $\alpha = 0.05$) được tính chính xác bằng tích phân phân phối $t$ phi tâm (*non-central Student/Welch $t$*), phân phối siêu bội–nhị thức chính xác (*exact unconditional Fisher power*) và phân phối Wald tiệm cận/mẫu nhỏ trên môi trường Python `.venv` của dự án.

### **3.1. Cơ sở Mở rộng Cỡ mẫu Thực phẩm Rắn từ $n_2 = 3 \rightarrow 11$ Nghiên cứu**

Ở đợt thu thập ban đầu (26 bài PAW tổng quát), kho dữ liệu sạch chỉ có $n_2 = 3$ bài thực phẩm rắn đối chiếu với $n_1 = 9$ bài huyền phù/tại chỗ ($N = 12$). Với thiết kế mất cân bằng $9\text{ vs }3$, ngưỡng hiệu ứng tối thiểu cần thiết để đạt lực kiểm định $80\%$ lên tới **Cohen's $d_{\text{MDES}} = 2.073$** và không đủ bậc tự do để ước lượng hồi quy đa biến 3 biến giải thích. Do đó, nhóm thực hiện đợt truy xuất có mục tiêu thứ hai trên OpenAlex (+14 PDF toàn văn thực phẩm rắn), nâng nhóm thực phẩm rắn lên **$n_2 = 11$ bài độc lập** (cân bằng hoàn hảo $11\text{ vs }11$ trên $N = 22$, và $9\text{ vs }11$ trên tập liên tục $N = 20$), giúp **hạ ngưỡng MDES xuống $d_{\text{MDES}} = 1.332$** (giảm $35.8\%$ ngưỡng phát hiện) và mở khóa tập $N = 16$ cho hồi quy đa biến Tobit MLE.

### **3.2. Bảng Tổng hợp Lực Kiểm định Đạt được (Achieved Power) & Ngưỡng MDES ($1 - \beta = 0.80, \alpha = 0.05$)**

| Bài toán & Mô hình Kiểm định | Cỡ mẫu & Bậc tự do | Ngưỡng MDES để đạt Power $1 - \beta = 0.80$ ($\alpha = 0.05$ hai phía) | Cỡ ảnh hưởng Thực tế Quan sát trong Nghiên cứu | Lực Kiểm định Đạt được ($1 - \beta$) & Đánh giá |
| :--- | :---: | :--- | :--- | :--- |
| **1. So sánh 2 nhóm liên tục ($N = 20$)**<br>• Student's $t$ / Welch's $t$<br>• Mann–Whitney $U$ ($\text{ARE} = 3/\pi$) | $n_1 = 9,\ n_2 = 11$<br>($\text{df}_{\text{pooled}} = 18$;<br>$\text{df}_{\text{Welch}} = 14.46$) | • Tham số $t$: **$d_{\text{MDES}} = 1.332$** ($\approx 1.730\ \log_{10}\text{ CFU}$ với $s_p = 1.299$; đạt $90\%$ power tại $d = 1.541$)<br>• Phi tham số MW: **$d_{\text{MDES}} = 1.367$** | $\Delta\bar{Y} = 2.313\ \log_{10}$<br>($3.828\text{ vs }1.514$)<br>**Cohen's $d = 1.78$**<br>($r_{\text{rb}} = 0.76,\ t_W = 3.842$) | • Student $t$: **$96.26\%$** ($> 0.95$)<br>• Mann–Whitney: **$95.41\%$**<br>• Welch $t$: **$94.69\%$**<br>$\Rightarrow$ **Vượt xa ngưỡng chuẩn $80\%$** |
| **2. Bảng chéo mốc $\ge 3.0\ \log_{10}$ ($N = 22$)**<br>• Exact Unconditional Fisher | $n_1 = 11,\ n_2 = 11$<br>($E_{\min} = 5.00$) | Với tỷ lệ nền Nhóm 1 $p_1 = 90.9\%$, phát hiện được mọi tỷ lệ Nhóm 2 **$p_2 \le 28.6\%$** (chênh lệch tối thiểu $|\Delta p| \ge 62.3\%$, Cohen's $h_{\text{MDES}} \approx 1.37$; xấp xỉ $\chi^2$: $h = 1.195$) | $p_1 = 90.9\%$ ($10/11$) vs<br>$p_2 = 18.2\%$ ($2/11$)<br>$\Delta p = 72.7\%$, **$\text{OR} = 45.0$**<br>**Cohen's $h = 1.648$**, $V = 0.730$ | • Exact Unconditional Fisher: **$93.50\%$**<br>$\Rightarrow$ **Đủ lực mạnh phát hiện sự sụp đổ tỷ lệ đạt chuẩn khử nhiễm** |
| **3a. Hồi quy đa biến Tobit MLE ($N = 16$)**<br>• Kiểm định hệ số $\beta_{\text{rắn}}$ (hiệu chỉnh `pH`, `contact_time_min`) | $N = 16$ ($9\text{ vs }7$; bảo toàn 2 bài LOD `P15`, `P21`) | Với $\text{SE}(\hat{\beta}_{\text{rắn}}) = 0.6785$:<br>• Tiệm cận Wald ($z_{\text{ncp}} = 2.802$): **$|\beta_{\text{MDES}}| = 1.901\ \log_{10}$**<br>• Mẫu nhỏ $t(\text{df}=12)$: $|\beta_{\text{MDES}}| = 2.071\ \log_{10}$ | $\hat{\beta}_{\text{rắn}} = -1.9984\ \log_{10}$<br>($\text{SE} = 0.6785,\ z = -2.945$)<br>$\text{LR }\chi^2(3) = 11.01$<br>($R^2_{\text{Cox-Snell}} = 0.498$) | • Asymptotic Wald: **$83.78\%$** ($\ge 0.80$)<br>• Bảo thủ $t(\text{df}=12)$: $77.15\%$<br>$\Rightarrow$ **Đạt mục tiêu $\ge 80\%$ nhờ giữ lại thông tin 2 bài chạm trần LOD** |
| **3b. Hồi quy đa biến OLS cắt cụt ($N = 14$)**<br>• Bỏ 2 bài chạm trần LOD | $N = 14,\ p = 3$<br>($\text{df}_{\text{resid}} = 10$) | Với $\text{SE}(\hat{\beta}_{\text{rắn}}) = 0.7659$, $\text{ncp}_{80\%} = 3.110$:<br>**$|\beta_{\text{MDES}}| = 2.382\ \log_{10}$** (đòi hỏi partial $R^2 \ge 0.492$, partial $f^2 \ge 0.691$) | $\hat{\beta}_{\text{rắn}} = -1.7205\ \log_{10}$<br>($\text{SE} = 0.7659,\ t = -2.246$)<br>$R^2 = 0.371$, overall $f^2 = 0.590$, partial $f^2_{\text{rắn}} = 0.505$ | • Exact $t(\text{df}=10)$: **$52.76\%$** ($< 0.80$)<br>$\Rightarrow$ **Minh chứng định lượng: Cắt bỏ 2 bài LOD làm sụt $31.0\%$ lực thống kê!** |

> [!TIP]
> **Ý nghĩa Phương pháp luận của Phân tích Power:** Phép đối chiếu mục **3a vs 3b** chứng minh bằng toán học tại sao SAP bắt buộc chọn **Gaussian Tobit MLE ($N = 16$)** làm mô hình chính cho Mục tiêu 2 thay vì OLS ($N = 14$): việc loại bỏ hai nghiên cứu đạt khử khuẩn hoàn toàn dưới ngưỡng đếm khuẩn lạc (`P15`, `P21`) không chỉ làm chệch hệ số $\hat{\beta}_{\text{rắn}}$ về $0$ ($-1.998 \rightarrow -1.720\ \log_{10}$) và tăng sai số chuẩn ($0.6785 \rightarrow 0.7659$), mà còn đánh tụt lực kiểm định từ **$83.78\%$ xuống chỉ còn $52.76\%$** (thiếu lực kiểm định *underpowered*). Đồng thời, cỡ mẫu $N = 16$ cũng giải thích khách quan vì sao các hiệu ứng phụ có biên độ vừa phải như biến thiên nhỏ của `pH` trong dải axit hẹp hay `contact_time_min` liên bài có lực kiểm định thấp ở cấp liên nghiên cứu và cần được làm sáng tỏ bằng thiết kế trực giao/giai thừa **Tầng 2 nội bài** (`P02` $N = 36, R^2 = 0.908$; `P10` $N = 24, \eta_p^2 = 0.856$, power $> 99.9\%$).

---

## **4. Phương án Dự phòng Giả định & 6 Kịch bản Phân tích Độ nhạy Tiền định (Pre-specified Alternative & Sensitivity Analyses)**

### **4.1. Thang Dự phòng Khi Vi phạm Giả định (Assumption-Violation Fallback Ladder)**

1. **Vi phạm phân phối chuẩn ($p_{\text{SW}} < 0.05$):** Chuyển quyền suy luận chính sang kiểm định phi tham số tương ứng đã chạy song hành (Mann–Whitney $U$ thay Welch's $t$; Wilcoxon signed-rank thay Paired $t$; Kruskal–Wallis + Holm thay One-Way ANOVA) và sử dụng khoảng tin cậy **Bootstrap phân vị / BCa ($B = 10{,}000$)** cho tham số hồi quy.
2. **Vi phạm đồng nhất phương sai ($p_{\text{Levene}} < 0.05$ hoặc $p_{\text{Breusch-Pagan}} < 0.05$):** Ở so sánh 2 nhóm, Welch's $t$-test đã tự động hiệu chỉnh phương sai lệch; ở hồi quy OLS, chuyển toàn bộ suy luận giá trị $p$ và $95\%\text{ CI}$ sang **sai số chuẩn vững MacKinnon–White HC3** (hoặc Cluster-Robust SE theo khối ở `P02`).
3. **Đa cộng tuyến cao ($\text{VIF} \ge 5.0$):** Không đưa đồng thời các biến hóa lý cộng tuyến chặt (như `orp_mv` và `pH` trong bảo quản `P05` có $\text{VIF}_{\text{ORP}} = 5.33$) vào cùng một phương trình diễn giải nhân quả riêng phần; tách thành tương quan đơn biến Pearson/Spearman hoặc giữ biến cơ chế trực tiếp (`h2o2_mg_l`, `contact_time_min` tại `P10`).
4. **Tần số kỳ vọng bảng chéo nhỏ ($E_{\min} < 5.0$ trong các tập con độ nhạy $N = 12, 13, 19, 20$):** Chỉ sử dụng **Fisher's Exact Test hai phía**, tuyệt đối không dùng giá trị $p$ tiệm cận của Pearson's $\chi^2$.

### **4.2. Sáu Kịch bản Kiểm định Độ nhạy Tiền định Toàn kho (6 Pre-specified Sensitivity Scenarios)**

Để đảm bảo kết luận nghiên cứu không phải là sản phẩm ngẫu nhiên của tiêu chí chọn bài, quy tắc chọn dòng đại diện hay sự pha trộn loại đối chứng, 6 kịch bản độ nhạy được tiền định thực thi đầy đủ (đối chiếu Bảng A1 báo cáo và Slide 12):

| Mã kịch bản | Thiết kế Kịch bản Độ nhạy Tiền định | Cỡ mẫu kiểm định | Giả thuyết rủi ro cần loại trừ & Tiêu chuẩn Đạt độ vững |
| :---: | :--- | :---: | :--- |
| **S1** | **Loại trừ bản thảo tiền công bố (`is_preprint == 0`, loại `P04` [3] Wang et al., 2024 — arXiv/Water Research)** | $N = 19$ liên tục ($8\text{ vs }11$) | Kiểm tra xem hiệu lực cao của bài preprint `P04` có kéo lệch trung bình Nhóm 1 hay không. *Yêu cầu:* Welch $p < 0.01$, Mann–Whitney $p < 0.01$ và Fisher $\ge 3\ \log_{10}\ p < 0.01$ (Thực tế đạt: $3.556\text{ vs }1.514\ \log_{10}$; Welch $p = 0.0037$, MW $p = 0.0068$, Fisher $p = 0.0055$). |
| **S2** | **Hoán đổi đại diện chuẩn tại 4 nghiên cứu đa điều kiện (`log10_reduction_alt4`:** `P02`, `P10`, `P28` chỉ tiêu tổng khuẩn hiếu khí APC, `P30`) | $N = 20$ ($9\text{ vs }11$) | Loại trừ thiên kiến chủ quan khi chọn 1 dòng đại diện/bài ở các bài có nhiều vi sinh vật hoặc chế độ thể tích. *Thực tế đạt:* $3.661\text{ vs }1.409\ \log_{10}$; Welch $p = 0.0027$, MW $p = 0.0049$, Fisher $p = 0.0045$ ($7/9\text{ vs }1/11$). |
| **S3** | **Hoán đổi đại diện mở rộng tại 6 nghiên cứu (`log10_reduction_alt6`:** thay đổi đồng thời thêm `P08`, `P28` mốc rửa 30 phút, và `P38`) | $N = 20$ ($9\text{ vs }11$) | Kiểm tra biên độ dao động cực đoan hơn khi ưu tiên các mốc ngâm dài trên thực phẩm rắn. *Thực tế đạt:* $3.683\text{ vs }1.523\ \log_{10}$; Welch $p = 0.0046$, MW $p = 0.0078$, Fisher $p = 0.0216$ ($7/9\text{ vs }2/11$). |
| **S4** | **Tách riêng tập con Đối chứng rửa Nước vô trùng / Đệm PBS:**<br>• **S4a (`in_water_pbs_7v6 == 1`):** Gồm `P28` ($7\text{ vs }6$)<br>• **S4b (`in_water_pbs_7v5 == 1`):** Nghiêm ngặt bỏ `P28` ($7\text{ vs }5$) | $N = 13$ ($7\text{v}6$) &<br>$N = 12$ ($7\text{v}5$) | Tách hoàn toàn hiệu ứng oxy hóa hóa học của PAW khỏi hiệu ứng rửa trôi cơ học của nước. Dù cỡ mẫu giảm gần một nửa, cả hai tập con đều phải giữ chiều chênh lệch $\approx 1.8\text{–}2.1\ \log_{10}$ và Welch $p < 0.05$ (*Thực tế đạt:* S4a $3.350\text{ vs }1.578$, Welch $p = 0.0444$, MW $p = 0.0513$; S4b $3.350\text{ vs }1.268$, Welch $p = 0.0292$, MW $p = 0.0480$). |
| **S5** | **Loại trừ nghiên cứu vỏ trứng dùng pH chuyển bảng (`ph_transferred_flag == 0`, loại `P05` [4]) khỏi mô hình Tobit đa biến** | $N = 15$ Tobit ($8\text{ vs }7$) | Đảm bảo sai số đo lường tiềm ẩn từ giá trị pH tham chiếu chuyển bảng tại `P05` không làm giả tạo hệ số nền mẫu rắn. *Thực tế đạt:* Mô hình vẫn có ý nghĩa ($\text{LR }p = 0.0164$) và $\hat{\beta}_{\text{rắn}} = -1.949\ \log_{10}$ (Wald $p = 0.0081$). |
| **S6** | **Kiểm chứng chéo Rút từng nghiên cứu Toàn kho (Leave-One-Study-Out — LOSO Jackknife)** cho cả Tobit MLE và OLS (+ ANOVA bảo thủ $n=3$ tại `P05`) | **16 vòng** Tobit ($N = 15$/vòng) & **14 vòng** OLS ($N = 13$/vòng) | Chứng minh không có bất kỳ nghiên cứu đơn lẻ nào (kể cả hai bài cận LOD `P15`, `P21` hay hai bài nông sản trơn `P28`, `P30`) chi phối kết luận hồi quy đa biến. *Thực tế đạt:* Qua toàn bộ 16 vòng LOSO Tobit, $\hat{\beta}_{\text{rắn}} \in [-2.331,\ -1.787]$ với **mọi Wald $p \le 0.0148$**; qua 14 vòng LOSO OLS, $\hat{\beta}_{\text{rắn}} \in [-2.079,\ -1.406]$. Tại `P05`, hạ cỡ mẫu lặp từ $n = 6$ xuống bảo thủ $n = 3$ vẫn đạt $F(3, 8) = 122.30,\ p = 5.06 \times 10^{-7}$. |

---

## **5. Ánh xạ Thực thi Tái lập Sang Mã nguồn (Traceability to Executable Notebooks)**

| Giai đoạn trong SAP | Tệp Dữ liệu & Notebook Thực thi | Hạt giống & Kiểm soát Tái lập |
| :--- | :--- | :--- |
| Làm sạch lỗi nhân bản 8 ô `P02`, lọc $\text{H}_2\text{O}_2$ mô phỏng `P08`, gắn cờ `censored_right` & trích chọn 22 đại diện | [`notebooks/01_cleaning_and_audit.ipynb`](../notebooks/01_cleaning_and_audit.ipynb) | Tất cả quy tắc lọc viết bằng hàm tất định (*deterministic Python*); kiểm tra tổng số dòng $120 \rightarrow 22$ |
| Thống kê mô tả Bảng 2, kiểm định giả định Shapiro–Wilk & Levene, trực quan hóa phân tầng Hình 1–3 | [`notebooks/02_eda_and_descriptive.ipynb`](../notebooks/02_eda_and_descriptive.ipynb) | Xuất bảng số liệu đối khớp 100% với Bảng 2 báo cáo và Slide 4 |
| Kiểm định Welch/MW, Kruskal–Wallis + Holm, Fisher/$\chi^2$, Kaplan–Meier/Log-Rank/Peto–Prentice, Tobit MLE ($N=22, N=16$) vs OLS+HC3 ($N=14$), LOSO 16/14 vòng, Bảng A1, Power/MDES & Phân tích nội bài `P02`/`P05`/`P10` | [`notebooks/03_inference_and_tobit.ipynb`](../notebooks/03_inference_and_tobit.ipynb) | Khóa cứng `np.random.seed(42)` cho phép hoán vị Peto–Prentice và Bootstrap $95\%\text{ CI}$ |
