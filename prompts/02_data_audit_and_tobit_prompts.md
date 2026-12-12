# NHẬT KÝ PROMPT 02: KIỂM TOÁN DỮ LIỆU, CHỐNG LẶP GIẢ & HỒI QUY KIỂM DUYỆT TOBIT MLE

**Liên kết biểu mẫu:** [`../docs/02_DATA_AUDIT_TEMPLATE.md`](../docs/02_DATA_AUDIT_TEMPLATE.md) | [`../docs/05_STATISTICAL_ANALYSIS_PLAN.md`](../docs/05_STATISTICAL_ANALYSIS_PLAN.md) | [`../docs/06_MODEL_EVALUATION_TEMPLATE.md`](../docs/06_MODEL_EVALUATION_TEMPLATE.md)

---

## PRM-04 — Kiểm toán Bảng Dữ liệu Sơ cấp & Xử lý Lỗi Bảng In / ND / Lặp Giả

- **Giai đoạn:** Kiểm toán chất lượng dữ liệu & Làm sạch (Tuần 5–6)
- **Công cụ:** Google Gemini / Antigravity Assistant + Python `pandas`
- **Lý do sử dụng (`Justification`):** Khi số hóa 120 dòng điều kiện PAW đơn thuần từ 22 bài báo, nhóm phát hiện các bất thường trong bảng gốc (đặc biệt ở bài thịt gà `P02`, bài nấm/vi khuẩn `P08`, bài lưu trữ `P01` và các bài chạm ngưỡng phát hiện `P15`, `P21`). Nhóm dùng AI để viết bộ quy tắc kiểm tra tự động (*data assertion checks*), đồng thời tự tay khóa chặt quy tắc không lặp giả.

### Nội dung Prompt (`Prompt Text`)
```text
Chúng tôi đã trích xuất bảng dữ liệu các điều kiện PAW đơn thuần từ 22 nghiên cứu độc lập (P01..P38). Trước khi chạy bất kỳ phân tích nào, hãy viết script kiểm toán dữ liệu trong Python đáp ứng các quy tắc làm sạch nghiêm ngặt sau:
1. Kiểm tra trùng lặp bất thường theo từng khối thực nghiệm: ở P02 (Royintarat 2020, thiết kế Taguchi L9 trên thịt gà và da gà), kiểm tra đối xứng các khối (nhiệt độ x thời gian x độ dày x loài vi khuẩn x loại mô).
2. Loại bỏ mọi dòng không phải PAW phóng điện thật (ví dụ dòng dung dịch H2O2 hóa học mô phỏng trong P08).
3. Kiểm toán giá trị "ND" (Not Detected) và cận giới hạn phát hiện LOD (như >= 4.0 log10 ở P15 và > 6.0 log10 ở P21): TUYỆT ĐỐI KHÔNG gán ND = 0 cho mức giảm vi sinh, mà phải tạo cột chỉ báo kiểm duyệt phải (censored_right / event indicator).
4. Tách bạch kiến trúc 2 tầng: Tầng 1 chỉ lấy ĐÚNG 1 dòng đại diện chuẩn cho mỗi nghiên cứu (N = 22) để chống lặp giả (pseudoreplication); kèm các cột/hàm sinh 5 kịch bản đổi đại diện và lọc đối chứng nước/PBS để kiểm tra độ nhạy.
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Sinh mã Python kiểm tra tính duy nhất và cân bằng tổ hợp nhân tố cho từng mã bài báo, gắn cờ `is_representative`, cờ kiểm duyệt phải cho `P15` và `P21`, và thống kê tỷ lệ khuyết thiếu (*missingness*) theo từng biến lý hóa (`pH`, `contact_time`, `ORP`, `H2O2`, `NO2`, `NO3`, `O3`).

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- **Phát hiện & xử lý `ERR-AI-01` và `ERR-AI-03`:**
  - Ở bản gợi ý thăm dò trước đó, AI từng đề xuất chạy $t$-test trực tiếp trên toàn bộ 120 dòng. Nhóm bác bỏ hoàn toàn cách làm này vì `P02` (36 dòng) và `P10` (27 dòng) sẽ thống trị mẫu, và khóa cứng Tầng 1 ở **$N = 22$ nghiên cứu độc lập** ($N = 20$ không bị chặn LOD).
  - Kiểm tra đối xứng khối trên PDF gốc của `P02` xác nhận **8 ô da trơn bị nhà xuất bản in trùng số liệu từ cột bên cạnh**; sau khi loại 8 ô lỗi in ấn này, tập dữ liệu nội bài `P02` còn đúng **36 ô sạch = 18 cặp khối trực giao hoàn chỉnh** ($\text{VIF} = 1,000$).
  - Kiểm tra `P01` phát hiện 2 dòng bảo quản lưu trữ có biến kết cục $Y$ nhưng không có bảng đo lý hóa $X$ tương ứng (do đó $Y$ đủ 120/120 dòng, $X$ đủ 118/120 dòng, và biểu đồ thăm dò phân loại theo điều kiện dùng $N = 117$ sau khi tách bạch minh bạch).

---

## PRM-05 — Xây dựng Hàm Hợp lý Cực đại Gaussian Tobit MLE Bị Chặn Phải & Đường cong Kaplan–Meier

- **Giai đoạn:** Mô hình hóa thống kê Tầng 1 (Tuần 7–8)
- **Công cụ:** Google Gemini / Antigravity Assistant + Python `scipy`, `statsmodels`
- **Lý do sử dụng (`Justification`):** Thư viện `statsmodels` chuẩn trên Python không tích hợp sẵn lớp `Tobit` đóng gói một dòng lệnh như R (`AER::tobit`) hay Stata (`intreg`/`tobit` với `ul()`). Nhóm dùng AI để hỗ trợ viết lớp `RightCensoredTobit` kế thừa `GenericLikelihoodModel` / tối ưu hóa BFGS/L-BFGS-B với ma trận Hessian giải tích/số, cũng như kiểm định Log-Rank và Peto–Prentice hoán vị cho $N = 22$.

### Nội dung Prompt (`Prompt Text`)
```text
Hãy viết mã Python (Python 3.11, scipy + statsmodels, random_seed = 42) cài đặt mô hình Hồi quy kiểm duyệt phải Gaussian Tobit MLE (Right-Censored Gaussian Tobit) cho bài toán mức giảm vi sinh Y (log10 CFU):
- Với nghiên cứu không bị chặn (delta_i = 1, N = 14 trong tập đủ pH + thời gian, hoặc N = 20 toàn kho): đóng góp vào log-likelihood là ln[(1/sigma) * phi((y_i - X_i*beta)/sigma)].
- Với nghiên cứu chạm trần giới hạn phát hiện LOD bị chặn phải (delta_i = 0 tại cận c_i: P15 >= 4.0 log10, P21 > 6.0 log10): đóng góp vào log-likelihood là ln[1 - Phi((c_i - X_i*beta)/sigma)].
Yêu cầu bắt buộc:
1. Tối ưu hóa theo tham số (beta, ln_sigma) để đảm bảo sigma > 0 tuyệt đối.
2. Tính sai số chuẩn (SE) từ nghịch đảo ma trận thông tin Fisher (Hessian tại cực đại), thống kê Wald z, p-value hai phía, khoảng tin cậy 95% CI, và kiểm định tỷ số hợp lý LR chi-square(df) so với mô hình rỗng (chỉ có Intercept + sigma).
3. Viết kèm unit test: khi đặt toàn bộ delta_i = 1 trên tập N = 14, hệ số beta của Tobit MLE phải trùng khớp tới chữ số thập phân thứ 6 với statsmodels OLS!
4. Cài đặt thêm đường cong vượt ngưỡng Kaplan-Meier, kiểm định Log-Rank và kiểm định Peto-Prentice (kèm p-value hoán vị chính xác với seed=42) trên toàn bộ N = 22 (11 Huyền phù/Tại chỗ vs 11 Thực phẩm rắn).
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Cung cấp hàm log-likelihood âm để tối ưu bằng `scipy.optimize.minimize` (kết hợp khởi tạo từ nghiệm OLS và tinh chỉnh bằng Newton-CG/BFGS + Hessian số chính xác cao), tính $\text{LR }\chi^2$, Wald $p$, 95% CI, cùng hàm Kaplan–Meier và Log-Rank / Peto–Prentice.

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- **Phát hiện & xử lý `ERR-AI-04`:** Kiểm tra kỹ dấu của đối số trong hàm phân phối tích lũy chuẩn: dùng `scipy.stats.norm.logsf((c_i - mu_i) / sigma)` (*log survival function* $\ln[1 - \Phi(z)]$) thay vì `np.log(1 - norm.cdf(z))` để triệt tiêu sai số tràn số dấu phẩy động (*floating-point underflow*) ở đuôi phân phối.
- **Chạy Unit Test đối chiếu OLS ($N = 14$):** Khi tắt cờ chặn phải trên 14 bài không bị chặn, hàm Tobit MLE tái tạo chính xác $\hat{\beta}_{\text{OLS}}$ tới $< 10^{-7}$ (`Intercept`, `pH = -0.3948`, `time = +0.0078`, `solid = -1.7205`).
- **Xác nhận kết quả chính thức trên $N = 16$:**
  - Gaussian Tobit MLE ($N = 16$): $\text{LR }\chi^2(3) = 11,01$ ($p = 0,0117$), $\hat{\sigma} = 1,247$, $\hat{\beta}_{\text{rắn}} = -1,9984$ ($\text{SE} = 0,6785$, Wald $p = 0,0032$).
  - So sánh trực tiếp với OLS bỏ 2 bài LOD ($N = 14$): $\hat{\beta}_{\text{rắn}} = -1,7205$ ($\text{SE} = 0,7659$, $p = 0,0485$, $p_{\text{HC3}} = 0,0407$, $R^2 = 0,371$). Điều này chứng minh rõ bằng thực nghiệm hiện tượng **thiên kiến cắt cụt (*truncation bias*)** làm co nhỏ $\sim 0,28\ \log_{10}$ độ lớn hiệu ứng khi bỏ điểm chạm trần LOD!

---

## PRM-06 — Phân tích Độ nhạy Toàn diện (Bảng A1) & Kiểm chứng Chéo LOSO 16/14 Vòng

- **Giai đoạn:** Kiểm định độ bền mô hình & Chống $p$-hacking (Tuần 8–9)
- **Công cụ:** Google Gemini / Antigravity Assistant + Python `.venv`
- **Lý do sử dụng (`Justification`):** Vì cỡ mẫu cấp nghiên cứu độc lập vừa phải ($N = 22$ tổng, $N = 16$ đủ biến đa biến), một bài báo ngoại lai đơn lẻ hoặc cách chọn dòng đại diện có thể chi phối kết quả. Nhóm yêu cầu AI sinh mã tự động hóa toàn bộ ma trận kiểm định độ nhạy và vòng lặp rút từng nghiên cứu (*Leave-One-Study-Out* — LOSO).

### Nội dung Prompt (`Prompt Text`)
```text
Hãy viết script Python chạy tự động và xuất bảng tổng hợp cho toàn bộ 7 kịch bản kiểm tra độ bền sau:
1. Kịch bản loại bản thảo preprint P04 [3] (còn N = 19 không bị chặn: 8 vs 11).
2. Kịch bản đổi đại diện ở 4 nghiên cứu đa dòng/đa chỉ tiêu (P02, P10, P28 sang APC, P30).
3. Kịch bản đổi đại diện mở rộng ở 6 nghiên cứu (+P08, P28 mốc 30 phút, P38).
4. Kịch bản chỉ giữ các bài dùng đối chứng rửa nước vô trùng/PBS có P28 (N = 13: 7 vs 6).
5. Kịch bản đối chứng nước/PBS nghiêm ngặt bỏ P28 (N = 12: 7 vs 5).
6. Kịch bản hồi quy Tobit bỏ bài vỏ trứng P05 [4] dùng pH chuyển bảng (còn N = 15).
7. Vòng lặp Leave-One-Study-Out (LOSO): rút lần lượt từng bài trong 16 bài của Tobit MLE (16 vòng) và 14 bài của OLS (14 vòng), ghi lại min/max của beta_solid và max của Wald p-value.
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Sinh hàm lặp qua từng kịch bản, chạy đồng thời Welch's $t$-test, Mann–Whitney $U$, Fisher's Exact ($\ge 3,0\ \log_{10}$) và 16 vòng LOSO Tobit + 14 vòng LOSO OLS.

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- Kiểm tra từng vòng trong 16 vòng LOSO của Tobit MLE: xác nhận không có bất kỳ nghiên cứu đơn lẻ nào làm đảo chiều hay làm mất ý nghĩa thống kê của biến nền thực phẩm rắn ($\hat{\beta}_{\text{rắn}} \in [-2,331;\ -1,787]$, toàn bộ 16 vòng đều có Wald $p \le 0,0148$).
- Trên tập đối chứng nước/PBS nhỏ ($N = 13$ và $N = 12$), nhóm kiểm tra tần số kỳ vọng nhỏ nhất của bảng $2 \times 2$ và ghi nhận trung thực rằng Fisher's Exact giảm lực kiểm định ($p = 0,1026$ và $p = 0,0720$ do cỡ mẫu chỉ còn 12–13 bài), trong khi kiểm định liên tục Welch's $t$ vẫn giữ ý nghĩa thống kê ($p = 0,0444$ và $p = 0,0292$). Sự minh bạch này được báo cáo nguyên vẹn trong Bảng A1 (Phụ lục A) và Slide 13.

---

## PRM-07 — Phân tích Nội bài Tầng 2 (`P02`, `P05`, `P10`) & Chẩn đoán Giả định

- **Giai đoạn:** Phân tích cơ chế vận hành nội bài — Mục tiêu 3 (Tuần 9)
- **Công cụ:** Google Gemini / Antigravity Assistant + `statsmodels`, `scipy`
- **Lý do sử dụng (`Justification`):** Viết mã kiểm định ghép cặp theo khối, Summary One-Way ANOVA từ $(\bar{x}_j, s_j, n_j)$ cho `P05`, Balanced Two-Way Blocked ANOVA cho `P10`, và OLS kèm sai số chuẩn cụm/HC3, VIF, Shapiro–Wilk, Breusch–Pagan cho `P02` và `P10`.

### Nội dung Prompt (`Prompt Text`)
```text
Viết mã Python thực hiện phân tích Tầng 2 (nội bài) cho 3 nghiên cứu có thiết kế thực nghiệm yếu tố đầy đủ:
1. P02 [2] (36 ô sạch thiết kế trực giao L9 trên thịt gà):
   - Kiểm định ghép cặp Paired t và Wilcoxon signed-rank cho 18 khối E. coli vs S. aureus và 18 khối Da thô vs Cơ gà.
   - Hồi quy OLS 5 biến (nhiệt độ, thời gian, độ dày, loài vi khuẩn, loại mô) kèm VIF, Shapiro-Wilk phần dư, Breusch-Pagan và sai số chuẩn gom cụm (clustered SE theo 18 khối).
2. P05 [4] (4 mốc thời gian rửa vỏ trứng tại chỗ 30, 60, 90, 120 giây):
   - Tính Summary One-Way ANOVA từ trung bình và SD công bố cho cả cỡ mẫu gốc n = 6/nhóm (df = 3, 20) và kịch bản bảo thủ n = 3/nhóm (df = 3, 8), kèm hậu kiểm cặp và tương quan lưu trữ 24h (k = 8, ORP vs hiệu lực).
3. P10 [7] (rửa vỏ trứng tại chỗ 1 vs 2 đầu phun x thể tích nước):
   - Ghép cặp 12 khối (2 đầu phun vs 1 đầu phun); Balanced Two-Way Blocked ANOVA kiểm định tương tác jets x volume (df = 3, 14) và partial eta-squared.
   - Trên 15 cấu hình 2 đầu phun báo cáo đủ RONS, tính tương quan Pearson và OLS đa biến (kèm p_HC3 và VIF).
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Sinh đầy đủ mã phân tích nội bài cho `P02`, `P05` và `P10` với các bảng chẩn đoán giả định.

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- Kiểm tra đặc tính đại số của thiết kế trực giao ở `P02` (36 ô sạch): xác nhận ma trận thiết kế cân bằng hoàn hảo nên mọi biến giải thích đều có $\text{VIF} = 1,000$, $R^2 = 0,908$ ($F = 58,89$, $p = 1,33 \times 10^{-14}$), phần dư chuẩn (Shapiro $p = 0,1656$) và phương sai đồng nhất (Breusch–Pagan $p = 0,6099$).
- Tại `P05` lưu trữ ($k = 8$), nhóm phát hiện $\text{VIF}_{\text{ORP}} = 5,33$ khi đưa đồng thời các biến hóa lý cộng tuyến vào OLS mẫu nhỏ, do đó chủ động ghi chú cảnh báo đa cộng tuyến rõ ràng trên Slide 10 và chỉ diễn giải tương quan đơn biến ($r = 0,720$, $p = 0,044$).
