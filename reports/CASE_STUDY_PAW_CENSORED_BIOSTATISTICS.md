# NGHIÊN CỨU TÌNH HUỐNG GIÁO DỤC (EDUCATIONAL CASE STUDY)
## Từ Ống nghiệm đến Thực phẩm Thực tế: Chống Lặp giả (Pseudoreplication) và Hồi quy Kiểm duyệt Phải (Gaussian Tobit MLE) trong Đánh giá Khử khuẩn bằng Nước Hoạt hóa Plasma (PAW)

**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*)  
**Đơn vị:** Đại học Bách khoa Hà Nội (HUST) — Năm học 2026  
**Biên soạn:** Phạm Trường Giang (`202414495`) & Nguyễn Tiến Lộc (`202414537`)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Đối tượng sử dụng:** Sinh viên đại học / sau đại học ngành Kỹ thuật Y sinh, Khoa học Dữ liệu Y sinh, Vi sinh Thực phẩm và Y tế Công cộng (Tuân thủ Mục 4.3 — *Sổ tay Hướng dẫn Dự án Học phần*)

---

## Mục tiêu Học tập của Case Study

Sau khi hoàn thành bài thực hành tình huống này, sinh viên có khả năng:
1. **Nhận diện bẫy lặp giả (*pseudoreplication*)** khi tổng hợp dữ liệu thứ cấp từ nhiều bài báo thực nghiệm có số dòng điều kiện không đồng đều (ví dụ: 120 dòng điều kiện từ 22 nghiên cứu độc lập).
2. **Hiểu bản chất của dữ liệu bị chặn phải bởi ngưỡng phát hiện (*Right-Censoring at Limit of Detection — LOD*)** trong vi sinh vật học ($\ge 4,0\ \log_{10}$ hoặc $> 6,0\ \log_{10}\ \text{CFU}$) và giải thích vì sao việc loại bỏ hoặc gán cứng cận LOD trong OLS gây ra **thiên kiến cắt cụt (*truncation/attenuation bias*)**.
3. **Tự cài đặt bằng Python** đường cong vượt ngưỡng **Kaplan–Meier / kiểm định Log-Rank** và hàm hợp lý cực đại **Gaussian Right-Censored Tobit MLE**, kèm kiểm chứng đơn vị (*unit test*) và kiểm chứng chéo **Leave-One-Study-Out (LOSO)**.
4. **Phiên dịch kết quả thống kê sang quyết định an toàn sinh học / an toàn thực phẩm:** đánh giá hậu quả của Dương tính giả (*ảo tưởng hiệu lực khử khuẩn trên thịt/cá từ dữ liệu ống nghiệm*) đối với nguy cơ ngộ độc thực phẩm.

---

## Phần 1. Bối cảnh Bài toán Y sinh & Vi sinh Thực phẩm

Các vụ bùng phát bệnh truyền qua thực phẩm do *Salmonella* Enteritidis, *Escherichia coli* O157:H7, *Listeria monocytogenes* và *Staphylococcus aureus* là gánh nặng y tế công cộng toàn cầu. Trong khử khuẩn thực phẩm và bề mặt vật liệu sinh học phi nhiệt, **Nước hoạt hóa plasma (Plasma-Activated Water — PAW)** được xem là ứng viên xanh thay thế hóa chất chứa clo (vốn tạo phụ phẩm gây ung thư trihalomethanes — THMs). Khi phóng điện plasma lạnh ở áp suất khí quyển vào nước sạch, dung dịch thu nhận hỗn hợp gốc oxy và nitơ hoạt tính (**RONS**: $\text{H}_2\text{O}_2$, $\text{O}_3$, $\text{NO}_2^-$, $\text{NO}_3^-$, peroxynitrite $\text{ONOOH}$) ở môi trường axit ($\text{pH } 2,0\text{–}3,5$).

Tuy nhiên, một nhóm kỹ sư y sinh – thực phẩm khi đọc y văn giai đoạn 2016–2026 gặp phải một **nghịch lý lớn**:
- Nhiều công bố khẳng định PAW tiêu diệt tới **$4,0\text{–}6,0\ \log_{10}\ \text{CFU}$** (tức diệt $99,99\% \rightarrow 99,9999\%$ vi khuẩn, thậm chí sạch khuẩn hoàn toàn dưới ngưỡng đếm khuẩn lạc **LOD**).
- Ngược lại, khi mang bình PAW tạo sẵn (*off-site*) đi rửa ức gà tươi, phi-lê cá chép, tôm thẻ hay rau mầm tự nhiên, mức giảm vi khuẩn chỉ đạt **$-0,01$ đến $1,60\ \log_{10}\ \text{CFU/g}$** (chưa đạt ngưỡng khử nhiễm thực tiễn tối thiểu $\ge 3,0\ \log_{10} = 99,9\%$).

**Câu hỏi đặt ra cho nhà khoa học dữ liệu:**
> Sự sụt giảm hiệu lực trên thực phẩm rắn lớn đến mức nào? Nó có phải chỉ là ảo giác do các bài thực phẩm rắn dùng PAW ít axit hơn (pH cao hơn) hoặc rửa nhanh hơn hay không? Và làm sao ước lượng chính xác khi hai nghiên cứu diệt khuẩn mạnh nhất trong nhóm lỏng chỉ báo cáo bất đẳng thức chạm trần giới hạn phát hiện ($\ge 4,0\ \log_{10}$ và $> 6,0\ \log_{10}$)?

---

## Phần 2. Bộ Dữ liệu Mẫu Sạch (Không chứa PII — Chuẩn Mở FAIR)

Bộ dữ liệu chuẩn hóa được trích xuất và kiểm toán từ **22 công bố thực nghiệm Open Access độc lập (2016–2026)** (tương ứng 120 dòng điều kiện PAW đơn thuần trong kho [`../data/`](../data/)):

- **100% không chứa thông tin định danh cá nhân (Zero PII/PHI):** Toàn bộ đơn vị thực nghiệm là huyền phù vi sinh vật *in vitro* hoặc mẫu thực phẩm.
- **Cấu trúc 22 nghiên cứu độc lập ($N = 22$, cân bằng 11 vs 11):**
  - **Nhóm 1 — Huyền phù lỏng / Rửa tại chỗ (`liquid_or_insitu`, $n = 11$):** 9 bài vi khuẩn tự do trong dung dịch (`P01`, `P04`, `P08`, `P11`, `P14`, `P15`, `P20`, `P21`, `P26`) và 2 bài rửa vỏ trứng ngay trong bồn đang phóng điện plasma *in-situ* (`P05`, `P10`). Trong đó có **2 nghiên cứu bị chặn phải ở ngưỡng LOD**: `P15` ($\ge 4,00\ \log_{10}$) và `P21` ($> 6,00\ \log_{10}$).
  - **Nhóm 2 — Thực phẩm rắn xử lý bằng PAW tạo sẵn (`solid_offsite`, $n = 11$):** Thịt gà (`P02`), rau bina (`P06`), váng đậu (`P24`), rau mầm củ cải (`P27`), dâu tây gây nhiễm (`P28`), giá đỗ (`P29`), xà lách gây nhiễm (`P30`), phi-lê cá chép (`P33`), tôm thẻ (`P35`), dâu tây tự nhiên (`P37`), khoai tây cắt tươi (`P38`).
- **Tập con đầy đủ biến đồng thời cho hồi quy đa biến ($N = 16$):** Gồm 16 nghiên cứu báo cáo đầy đủ cả **độ axit `pH`** và **thời gian tiếp xúc `contact_time_min`** (9 bài Nhóm 1 — gồm cả `P15`, `P21` bị chặn phải — và 7 bài Nhóm 2: `P06`, `P27`, `P28`, `P29`, `P30`, `P37`, `P38`).

### Bảng Dữ liệu Mẫu Cấp Nghiên cứu Độc lập ($N = 22$)

| Mã bài (`study_id`) | Tài liệu gốc | Nhóm nền mẫu (`matrix_group`) | Phân tầng 3 nhóm | Mức giảm $\log_{10}$ (`y_obs`) | Bị chặn phải LOD (`is_censored`) | pH PAW | Thời gian (phút) | Đạt $\ge 3,0\ \log_{10}$ |
| :-: | :-: | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `P01` | [1] Shen 2016 | Huyền phù/Tại chỗ | 1a. Huyền phù | 5,20 | 0 (Chính xác) | 2,33 | 20,0 | Có (1) |
| `P04` | [3] Wang 2024 | Huyền phù/Tại chỗ | 1a. Huyền phù | 6,00 | 0 (Chính xác) | 2,20 | 15,0 | Có (1) |
| `P05` | [4] Lin 2019 | Huyền phù/Tại chỗ | 1b. Vỏ trứng *in-situ* | 3,63 | 0 (Chính xác) | 2,51 | 1,0 | Có (1) |
| `P08` | [6] Rotondo 2025 | Huyền phù/Tại chỗ | 1a. Huyền phù | 3,12 | 0 (Chính xác) | 2,95 | 15,0 | Có (1) |
| `P10` | [7] Lin 2020 | Huyền phù/Tại chỗ | 1b. Vỏ trứng *in-situ* | 3,70 | 0 (Chính xác) | 2,61 | 1,0 | Có (1) |
| `P11` | [8] Mentheour 2022 | Huyền phù/Tại chỗ | 1a. Huyền phù | 3,52 | 0 (Chính xác) | 3,00 | 10,0 | Có (1) |
| `P14` | [9] Lee 2022 | Huyền phù/Tại chỗ | 1a. Huyền phù | 4,48 | 0 (Chính xác) | — | — | Có (1) |
| `P15` | [10] Miranda 2023 | Huyền phù/Tại chỗ | 1a. Huyền phù | **4,00** ($\ge 4,0$) | **1 (Chặn phải LOD)** | 2,60 | 10,0 | Có (1) |
| `P20` | [11] Tsoukou 2021 | Huyền phù/Tại chỗ | 1a. Huyền phù | 4,00 | 0 (Chính xác) | 2,65 | 15,0 | Có (1) |
| `P21` | [12] Simon 2022 | Huyền phù/Tại chỗ | 1a. Huyền phù | **6,00** ($> 6,0$) | **1 (Chặn phải LOD)** | 2,42 | 60,0 | Có (1) |
| `P26` | [14] Yao 2023 | Huyền phù/Tại chỗ | 1a. Huyền phù | 0,80 | 0 (Chính xác) | — | — | Không (0) |
| `P02` | [2] Royintarat 2020 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 0,36 | 0 (Chính xác) | — | 60,0 | Không (0) |
| `P06` | [5] Vaka 2019 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 1,00 | 0 (Chính xác) | 2,30 | 6,0 | Không (0) |
| `P24` | [13] Zhai 2019 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 1,26 | 0 (Chính xác) | — | 30,0 | Không (0) |
| `P27` | [15] Joe 2026 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 0,88 | 0 (Chính xác) | 3,02 | 5,0 | Không (0) |
| `P28` | [16] Bakla 2025 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 3,13 | 0 (Chính xác) | 2,80 | 15,0 | Có (1) |
| `P29` | [17] Yoon 2026 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 1,35 | 0 (Chính xác) | 2,85 | 5,0 | Không (0) |
| `P30` | [18] Evran 2024 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 3,46 | 0 (Chính xác) | 2,55 | 10,0 | Có (1) |
| `P33` | [19] Du 2024 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 1,05 | 0 (Chính xác) | — | 10,0 | Không (0) |
| `P35` | [20] Phan-umong 2023 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | −0,01 | 0 (Chính xác) | — | — | Không (0) |
| `P37` | [21] Dhungana 2025 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 2,49 | 0 (Chính xác) | 3,20 | 15,0 | Không (0) |
| `P38` | [22] Aihaiti 2023 | Thực phẩm rắn *off-site* | 1c. Thực phẩm rắn | 1,68 | 0 (Chính xác) | 3,15 | 5,0 | Không (0) |

*(Ghi chú: Giá trị chính xác tới từng chữ số thập phân của toàn bộ biến được lưu trong tệp CSV đã làm sạch tại thư mục [`../data/`](../data/) và thực thi trực tiếp trong [`../notebooks/03_inference_and_tobit.ipynb`](../notebooks/03_inference_and_tobit.ipynb)).*

---

## Phần 3. Hệ thống Câu hỏi Thảo luận Phân tầng (Discussion Questions)

### Mức độ 1 — Nhận diện Sai lầm Thiết kế & Kiểm toán Dữ liệu (Cơ bản)
- **Câu hỏi 1.1 (Bẫy lặp giả — Pseudoreplication):** Giả sử một sinh viên gom toàn bộ **120 dòng điều kiện** từ 22 bài báo (trong đó riêng bài thịt gà `P02` đóng góp 36 dòng có mức giảm quanh $0,25\ \log_{10}$, còn bài vỏ trứng `P10` đóng góp 27 dòng) vào một hàm `scipy.stats.ttest_ind` duy nhất và báo cáo $p < 10^{-10}$. Hãy chỉ ra vì sao phép kiểm định này vi phạm giả định nền tảng của thống kê suy diễn và thiên lệch theo hướng nào?
- **Câu hỏi 1.2 (Lỗi dữ liệu sơ cấp & Giá trị `"ND"`):** Trong bảng kết quả đếm khuẩn lạc sau xử lý PAW, nhiều tác giả ghi `"ND"` (*Not Detected* — không mọc khuẩn lạc trên đĩa thạch ở độ pha loãng $10^{-1}$). Nếu một trợ lý AI tự động chuyển `"ND"` thành số `0` khi nhập cột mức giảm $\log_{10}$, sai lầm tai hại gì đã xảy ra?

### Mức độ 2 — Lựa chọn Kiểm định & Thiên kiến Cắt cụt (Trung cấp)
- **Câu hỏi 2.1 (Tham số vs Phi tham số & Bảng chéo $2 \times 2$):** Trên tập $N = 20$ bài không bị chặn LOD (9 vs 11), hãy giải thích vì sao cần kiểm tra Shapiro–Wilk và Levene trước khi báo cáo song song Welch's $t$-test và Mann–Whitney $U$ kèm kích thước hiệu ứng (Cohen's $d$, rank-biserial $r$). Với bảng $2 \times 2$ đạt ngưỡng $\ge 3,0\ \log_{10}$ trên $N = 22$ (10/11 vs 2/11), tần số kỳ vọng ô nhỏ nhất bằng bao nhiêu và khi nào bắt buộc ưu tiên Fisher's Exact thay vì Pearson $\chi^2$?
- **Câu hỏi 2.2 (Cái giá của việc vứt bỏ điểm chạm trần LOD):** Khi xây dựng mô hình hồi quy đa biến $Y \sim \text{pH} + \text{Thời gian} + \text{Nền rắn}$, nếu bạn loại bỏ 2 bài chạm trần LOD (`P15` $\ge 4,0$ và `P21` $> 6,0$) để chạy OLS thông thường ($N = 14$), hệ số $\hat{\beta}_{\text{rắn}}$ sẽ bị lệch về phía $0$ hay ra xa $0$ so với giá trị thực? Giải thích bằng trực quan hình học!

### Mức độ 3 — Mô hình hóa Hợp lý Cực đại & Quyết định Rủi ro Y sinh (Nâng cao)
- **Câu hỏi 3.1 (Hàm Log-Likelihood của Gaussian Right-Censored Tobit):** Viết biểu thức toán học chính xác của hàm log-likelihood cho mô hình hồi quy tuyến tính có biến phụ thuộc tuân theo phân phối chuẩn $Y_i^* = x_i'\beta + \varepsilon_i$, $\varepsilon_i \sim \mathcal{N}(0, \sigma^2)$, nhưng ta chỉ quan sát được $Y_i = Y_i^*$ khi $\delta_i = 1$ (không bị chặn) và biết $Y_i^* \ge c_i$ khi $\delta_i = 0$ (bị chặn phải tại ngưỡng phát hiện $c_i$).
- **Câu hỏi 3.2 (Quản trị Rủi ro An toàn Sinh học):** Một doanh nghiệp chế biến thịt gia cầm đọc các bài báo ống nghiệm ($4\text{–}6\ \log_{10}$) và quyết định bỏ hoàn toàn bể rửa clo để chuyển sang ngâm ức gà trong bể PAW tạo sẵn 10 phút mà không thử nghiệm vi sinh thực tế. Hãy phân loại sai lầm quyết định này (Dương tính giả hay Âm tính giả về hiệu lực khử nhiễm), giải thích cơ chế hóa sinh vì sao protein/lipid trên thịt gà vô hiệu hóa PAW tạo sẵn, và đề xuất giải pháp kỹ thuật dựa trên kết quả phân tích nội bài `P05` và `P10`.

---

## Phần 4. Hướng dẫn Giải Từng Bước bằng Mã nguồn Python Chuẩn Tái lập

Dưới đây là lời giải mẫu hoàn chỉnh trên **Python 3.11** (`random_seed = 42`), kết nối trực tiếp với pipeline trong [`../notebooks/03_inference_and_tobit.ipynb`](../notebooks/03_inference_and_tobit.ipynb).

### Bước 1: Chống lặp giả & Kiểm định 2 nhóm trên tập không bị chặn ($N = 20$) + Bảng chéo ($N = 22$)

**Nguyên tắc giải:**
- Không gộp 120 dòng điều kiện vào kiểm định cấp nghiên cứu. Thu gọn mỗi nghiên cứu về đúng **1 đại diện chuẩn tiền định** ($N = 22$), tách 20 bài có giá trị liên tục chính xác ($9$ Huyền phù/Tại chỗ vs $11$ Thực phẩm rắn tạo sẵn) để chạy Welch's $t$-test và Mann–Whitney $U$.
- Trên bảng $2 \times 2$ đạt ngưỡng $\ge 3,0\ \log_{10}$ ($N = 22$: $10/11$ vs $2/11$), tổng hàng là $(11, 11)$ và tổng cột là $(12\text{ đạt}, 10\text{ không đạt})$, nên tần số kỳ vọng nhỏ nhất là $E_{\min} = \frac{11 \times 10}{22} = 5,00$ (vừa đủ ngưỡng $\ge 5$ của Pearson $\chi^2$, nhưng ở các phân nhóm độ nhạy $N = 12\text{–}13$ thì $E_{\min} < 5$ nên Fisher's Exact luôn là chuẩn vàng).

```python
import numpy as np
import pandas as pd
from scipy import stats

np.random.seed(42)

# Đọc trực tiếp bảng đại diện 22 nghiên cứu độc lập từ thư mục data/processed/
df_studies = pd.read_csv("data/processed/paw_study_level.csv")

# Tách tập chính không bị chặn phải LOD (N = 20: 9 lỏng/tại chỗ vs 11 rắn tạo sẵn)
uncensored = df_studies[df_studies["censored_right"] == 0]
g1 = uncensored.loc[uncensored["is_solid_offsite"] == 0, "log10_reduction"].to_numpy()
g2 = uncensored.loc[uncensored["is_solid_offsite"] == 1, "log10_reduction"].to_numpy()

# 1. Kiểm tra giả định chuẩn & phương sai
_, p_shapiro_all = stats.shapiro(uncensored["log10_reduction"])
_, p_levene = stats.levene(g1, g2)

# 2. Kiểm định Welch's t-test & Mann-Whitney U
t_stat, p_welch = stats.ttest_ind(g1, g2, equal_var=False)
u_stat, p_mw = stats.mannwhitneyu(g1, g2, alternative="two-sided")

# 3. Kích thước hiệu ứng: Cohen's d (gộp phương sai) & Rank-biserial r
n1, n2 = len(g1), len(g2)
s_pooled = np.sqrt(((n1 - 1) * g1.var(ddof=1) + (n2 - 1) * g2.var(ddof=1)) / (n1 + n2 - 2))
cohen_d = (g1.mean() - g2.mean()) / s_pooled
rank_biserial_r = 2 * u_stat / (n1 * n2) - 1

# 4. Kiểm định Fisher's Exact & Chi-square cho ngưỡng >= 3.0 log10 trên toàn bộ N = 22
ct = pd.crosstab(df_studies["matrix_group"], df_studies["achieved_3log"])
# Đảm bảo thứ tự bảng 2x2: [[10, 1], [2, 9]]
table_2x2 = np.array([[10, 1], [2, 9]])
_, p_fisher = stats.fisher_exact(table_2x2, alternative="two-sided")
chi2_val, p_chi2, _, expected = stats.chi2_contingency(table_2x2, correction=False)
cramers_v = np.sqrt(chi2_val / table_2x2.sum())

print(f"Shapiro p = {p_shapiro_all:.4f} | Levene p = {p_levene:.4f}")
print(f"Nhóm 1 (n={n1}): {g1.mean():.3f} ± {g1.std(ddof=1):.3f} vs Nhóm 2 (n={n2}): {g2.mean():.3f} ± {g2.std(ddof=1):.3f}")
print(f"Chênh lệch = {g1.mean() - g2.mean():.3f} log10 | Welch t = {t_stat:.3f} (p = {p_welch:.4f})")
print(f"Mann-Whitney U = {u_stat:.1f} (p = {p_mw:.4f}) | Cohen's d = {cohen_d:.2f} | r_rb = {rank_biserial_r:.2f}")
print(f"Fisher >=3 log10 (N=22): p = {p_fisher:.4f} | Chi2 = {chi2_val:.2f} (p = {p_chi2:.4f}) | V = {cramers_v:.3f} | E_min = {expected.min():.2f}")
```

**Kết quả chuẩn cần đạt:**
- `Nhóm 1 (n=9): 3.828 ± 1.501` vs `Nhóm 2 (n=11): 1.514 ± 1.111` (chênh lệch $+2,313\ \log_{10}$).
- `Welch t = 3.842 (p = 0.0017)`, `Mann-Whitney U = 87.0 (p = 0.0049)`, `Cohen's d = 1.78`, `r_rb = 0.76`.
- `Fisher p = 0.0019`, `Chi2 = 11.73 (p = 0.0006)`, `Cramér's V = 0.730`, `E_min = 5.00`.

---

### Bước 2: Cài đặt Hồi quy Kiểm duyệt Phải Gaussian Tobit MLE ($N = 16$) Đối chiếu OLS ($N = 14$) & Kiểm định LOSO

**Công thức toán học cốt lõi:**
Gọi $y_i$ là mức giảm $\log_{10}\ \text{CFU}$ quan sát được (hoặc cận dưới LOD $c_i$), $r_i \in \{0, 1\}$ là cờ bị chặn phải (`censored_right = 1` nếu chạm trần LOD như `P15`, `P21`; `0` nếu quan sát chính xác), và $\mu_i = x_i'\beta$. Hàm log-likelihood toàn mẫu là:

$$\ln \mathcal{L}(\beta, \sigma) = \sum_{i: r_i = 0} \left[ -\ln \sigma + \ln \phi\left(\frac{y_i - x_i'\beta}{\sigma}\right) \right] + \sum_{i: r_i = 1} \ln\left[ 1 - \Phi\left(\frac{y_i - x_i'\beta}{\sigma}\right) \right]$$

Khi tối ưu hóa số trên máy tính, ta tham số hóa $\theta = (\beta_0, \beta_1, \dots, \beta_k, \ln \sigma)$ để đảm bảo $\sigma = e^{\ln \sigma} > 0$, và sử dụng hàm `scipy.stats.norm.logsf` cho $\ln[1 - \Phi(z)]$ để tránh tràn số dấu phẩy động.

```python
import numpy as np
import statsmodels.api as sm
from scipy import optimize, stats


def fit_right_censored_tobit(X: np.ndarray, y: np.ndarray, censored_right: np.ndarray):
    """
    Ước lượng hợp lý cực đại Gaussian Tobit bị chặn phải (Right-Censored Tobit MLE).
    - X: ma trận thiết kế (N, k) đã gồm cột hệ số chặn (intercept)
    - y: vector giá trị quan sát hoặc cận dưới LOD (N,)
    - censored_right: vector boolean/int (1 = bị chặn phải >= y_i, 0 = chính xác)
    """
    c_mask = np.asarray(censored_right, dtype=bool)
    u_mask = ~c_mask
    n, k = X.shape

    # Khởi tạo tham số ban đầu từ nghiệm OLS
    beta_init, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid_init = y - X @ beta_init
    sigma_init = max(np.std(resid_init, ddof=0), 0.25)
    theta0 = np.concatenate([beta_init, [np.log(sigma_init)]])

    def neg_loglik(theta):
        beta = theta[:-1]
        sigma = np.exp(theta[-1])
        z = (y - X @ beta) / sigma
        ll_exact = np.sum(stats.norm.logpdf(z[u_mask]) - theta[-1])
        ll_cens = np.sum(stats.norm.logsf(z[c_mask])) if np.any(c_mask) else 0.0
        return -(ll_exact + ll_cens)

    res = optimize.minimize(neg_loglik, theta0, method="BFGS", options={"gtol": 1e-10, "maxiter": 2000})

    # Tính ma trận Hessian số chính xác cao bằng sai phân trung tâm tại cực đại
    eps = 1e-5
    m = len(res.x)
    H = np.zeros((m, m))
    for i in range(m):
        for j in range(i, m):
            ei, ej = np.zeros(m), np.zeros(m)
            ei[i], ej[j] = eps, eps
            f_pp = neg_loglik(res.x + ei + ej)
            f_pm = neg_loglik(res.x + ei - ej)
            f_mp = neg_loglik(res.x - ei + ej)
            f_mm = neg_loglik(res.x - ei - ej)
            H[i, j] = H[j, i] = (f_pp - f_pm - f_mp + f_mm) / (4 * eps * eps)

    cov = np.linalg.inv(H)
    se_beta = np.sqrt(np.diag(cov)[:k])
    beta_hat = res.x[:k]
    sigma_hat = float(np.exp(res.x[-1]))
    z_wald = beta_hat / se_beta
    p_wald = 2 * stats.norm.sf(np.abs(z_wald))
    ci_low = beta_hat - 1.959964 * se_beta
    ci_high = beta_hat + 1.959964 * se_beta

    # Mô hình rỗng (chỉ Intercept + ln_sigma) để tính kiểm định tỷ số hợp lý LR chi-square
    X_null = np.ones((n, 1))
    theta_null0 = np.array([np.mean(y), np.log(max(np.std(y), 0.25))])

    def neg_ll_null(th):
        z0 = (y - th[0]) / np.exp(th[1])
        return -(np.sum(stats.norm.logpdf(z0[u_mask]) - th[1]) + (np.sum(stats.norm.logsf(z0[c_mask])) if np.any(c_mask) else 0.0))

    res_null = optimize.minimize(neg_ll_null, theta_null0, method="BFGS", options={"gtol": 1e-10})
    ll_full = -res.fun
    ll_null = -res_null.fun
    lr_chi2 = 2 * (ll_full - ll_null)
    lr_p = stats.chi2.sf(lr_chi2, df=k - 1)

    return {
        "beta": beta_hat,
        "se": se_beta,
        "z": z_wald,
        "p": p_wald,
        "ci_95": np.column_stack([ci_low, ci_high]),
        "sigma": sigma_hat,
        "ll_full": ll_full,
        "lr_chi2": lr_chi2,
        "lr_p": lr_p,
    }


# Áp dụng trên 16 nghiên cứu đủ đồng thời pH và thời gian tiếp xúc
reg_df = df_studies[df_studies["in_multivariate_16"] == 1].copy()

X_16 = sm.add_constant(reg_df[["pH", "contact_time_min", "is_solid_offsite"]].to_numpy(dtype=float))
y_16 = reg_df["log10_reduction"].to_numpy(dtype=float)
c_16 = reg_df["censored_right"].to_numpy(dtype=int)

tobit_res = fit_right_censored_tobit(X_16, y_16, c_16)
print(f"Tobit MLE (N=16): LR chi2(3) = {tobit_res['lr_chi2']:.2f} (p = {tobit_res['lr_p']:.4f}), sigma = {tobit_res['sigma']:.3f}")
for name, b, se, p, ci in zip(["Intercept", "pH", "contact_time_min", "is_solid_offsite"],
                              tobit_res["beta"], tobit_res["se"], tobit_res["p"], tobit_res["ci_95"]):
    print(f"  {name:18s}: beta = {b:+.4f}, SE = {se:.4f}, Wald p = {p:.4f}, 95% CI [{ci[0]:+.3f}, {ci[1]:+.3f}]")

# Kiểm chứng chéo Leave-One-Study-Out (LOSO) 16 vòng
loso_betas, loso_ps = [], []
for idx in range(len(reg_df)):
    mask = np.ones(len(reg_df), dtype=bool)
    mask[idx] = False
    r_i = fit_right_censored_tobit(X_16[mask], y_16[mask], c_16[mask])
    loso_betas.append(r_i["beta"][3])
    loso_ps.append(r_i["p"][3])

print(f"LOSO 16 vòng (beta_solid): [{min(loso_betas):.3f}, {max(loso_betas):.3f}], max Wald p = {max(loso_ps):.4f}")

# Đối chiếu với OLS khi vứt bỏ 2 bài chạm trần LOD (N = 14)
unc_mask = ~c_16.astype(bool)
ols_fit = sm.OLS(y_16[unc_mask], X_16[unc_mask]).fit()
ols_hc3 = ols_fit.get_robustcov_results(cov_type="HC3")
print(f"OLS bỏ LOD (N=14): beta_solid = {ols_fit.params[3]:+.4f}, p_OLS = {ols_fit.pvalues[3]:.4f}, p_HC3 = {ols_hc3.pvalues[3]:.4f}, R2 = {ols_fit.rsquared:.3f}")
```

### Bước 3: Diễn giải Kết quả & Kết luận Y sinh / An toàn Thực phẩm (Đáp án Thảo luận)

1. **Bằng chứng định lượng về Thiên kiến Cắt cụt (*Truncation Bias*):**
   - Trong mô hình **Gaussian Tobit MLE ($N = 16$)** bảo toàn hai bài đạt trần giới hạn phát hiện (`P15` $\ge 4,0$ và `P21` $> 6,0$), nền thực phẩm rắn xử lý bằng PAW tạo sẵn làm giảm hiệu lực **$-1,9984\ \log_{10}$** ($\text{SE} = 0,6785$, Wald $p = 0,0032$, $\text{LR }\chi^2(3) = 11,01$, $p = 0,0117$). Qua toàn bộ 16 vòng rút từng bài **LOSO**, hệ số này luôn giữ trong khoảng hẹp **$[-2,331;\ -1,787]$** với mọi $p \le 0,0148$.
   - Ngược lại, khi loại bỏ 2 bài hiệu lực cao nhất chạm trần LOD để chạy **OLS thông thường ($N = 14$)**, trung bình nhóm lỏng bị kéo tụt giả tạo, làm hệ số nền rắn bị co nhỏ xuống **$-1,7205\ \log_{10}$** ($p = 0,0485$, mô hình tổng thể mất ý nghĩa $F = 1,97, p = 0,1832$).
2. **Đáp án Quản trị Rủi ro Triển khai Công nghiệp (Câu 3.2):**
   - Việc ngoại suy trực tiếp hiệu lực $4\text{–}6\ \log_{10}$ từ ống nghiệm sang dây chuyền rửa thịt gia cầm bằng PAW tạo sẵn là một sai lầm **Dương tính giả về hiệu lực khử nhiễm (*False Positive Decontamination Claim*)** cực kỳ nguy hiểm: thực tế trên thịt gà (`P02`), PAW tạo sẵn chỉ giảm trung bình **$0,245 \pm 0,132\ \log_{10}\ \text{CFU/g}$** (tức để sót lại hơn $56\%$ lượng vi khuẩn gây bệnh!), dẫn tới nguy cơ trực tiếp gây ngộ độc thực phẩm hàng loạt do *Salmonella* hoặc *Campylobacter*.
   - **Cơ chế hóa sinh:** Protein, axit amin tự do, lipid và dịch tiết mô cơ trên thực phẩm rắn phản ứng tiêu thụ tức thì các gốc oxy hóa ($\text{ONOOH}$, $\text{O}_3$, $\cdot\text{OH}$) trong PAW tạo sẵn trước khi chúng xuyên qua được các khe nhám vi mô hoặc màng sinh học (*biofilm*).
   - **Khuyến nghị kỹ thuật từ bằng chứng nội bài (`P05` & `P10`):** Để ứng dụng trên nền thực phẩm phức tạp hoặc thể tích bể rửa lớn (1000 mL), hệ thống cần chuyển sang **phóng điện plasma tại chỗ (*in-situ*) đa đầu phun (2 jets)** nhằm cấp bù liên tục gốc hoạt tính sống ngắn (tương tác số đầu phun $\times$ thể tích ở `P10`: $F(3, 14) = 27,78$, $p = 3,74 \times 10^{-6}$, giữ hiệu lực ổn định $2,733\text{–}3,223\ \log_{10}$ ngay cả ở 1000 mL) hoặc kết hợp rào cản vật lý như siêu âm, đồng thời bắt buộc kiểm chứng đếm khuẩn lạc CFU thực tế theo quy chuẩn HACCP.
