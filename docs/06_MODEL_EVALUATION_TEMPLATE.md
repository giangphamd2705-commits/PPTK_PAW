# **BIỂU MẪU 06: ĐÁNH GIÁ MÔ HÌNH & DIỄN GIẢI RỦI RO Y SINH – AN TOÀN THỰC PHẨM (MODEL EVALUATION & CLINICAL/BIOMEDICAL RISK ASSESSMENT)**

**Đề tài:** Đánh giá Định lượng Các Yếu tố Lý hóa và Vận hành Quyết định Hiệu quả Bất hoạt Vi sinh vật của Nước Hoạt hóa Plasma (PAW): Phân tích Thứ cấp và Hồi quy Kiểm duyệt từ 22 Nghiên cứu Thực nghiệm Độc lập  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*) — Đại học Bách khoa Hà Nội (HUST, 2026)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Nhóm sinh viên thực hiện:** Phạm Trường Giang (MSSV: `202414495`) • Nguyễn Tiến Lộc (MSSV: `202414537`)

---

## **1. Hệ thống Chỉ số Hiệu năng Đa chiều (Multi-Dimensional Performance Metrics)**

Khác với bài toán học máy hộp đen thuần túy, hệ thống mô hình trong nghiên cứu này đóng vai trò vừa **ước lượng độ lớn hiệu ứng nhân quả – cơ chế** (trên biến liên tục bị chặn phải ngưỡng phát hiện LOD `log10_reduction`), vừa **phân loại khả năng đạt chuẩn khử nhiễm thực hành** ($\ge 3.0\ \log_{10}\text{ CFU}$, tương ứng tiêu diệt $\ge 99.9\%$ mật độ vi sinh vật gây bệnh/hư hỏng). Do đó, hiệu năng mô hình được đánh giá trên cả 3 bình diện: (1) Hồi quy kiểm duyệt hợp lý cực đại (Tobit MLE), (2) Hồi quy tuyến tính OLS cấp nghiên cứu và nội bài, và (3) Phân loại ngưỡng khử nhiễm nhị phân.

### **1.1. Hiệu năng Các Mô hình Hồi quy Liên tục & Kiểm duyệt Phải (Censored Tobit MLE vs. OLS)**

| Mô hình & Tập dữ liệu đánh giá | Cỡ mẫu ($N, \text{df}$) | Chỉ số Hợp lý / Giải thích phương sai ($\text{LR }\chi^2,\ R^2,\ \text{Pseudo-}R^2$) | Sai số Dự báo & Tham số Cốt lõi ($\hat{\sigma}$, RMSE, MAE, $\hat{\beta}$) | Kiểm định Ý nghĩa Tổng thể & Đánh giá Kỹ thuật |
| :--- | :---: | :--- | :--- | :--- |
| **1. Gaussian Tobit MLE Đa biến (Mô hình chính Mục tiêu 2)**<br>`log10_reduction ~ is_solid_offsite + pH + contact_time_min` (bảo toàn 2 bài chặn phải LOD `P15`, `P21`) | $N = 16$<br>($14$ chính xác + $2$ cận phải LOD) | • **$\text{LR }\chi^2(3) = 11.01$**<br>• Cox–Snell $R^2_{\text{CS}} = 1 - e^{-11.01/16} = \mathbf{0.498}$<br>• **McFadden pseudo-$R^2 = 0.183$** (`Hessian min eig = 0.234`) | • Độ lệch chuẩn tiềm ẩn: **$\hat{\sigma} = 1.247\ \log_{10}$**<br>• **$\hat{\beta}_{\text{rắn}} = -1.9984$** ($\text{SE} = 0.6785$, Wald $p = 0.0032$)<br>• $\hat{\beta}_{\text{pH}} = -0.5553$ ($p = 0.3762$)<br>• $\hat{\beta}_{\text{time}} = +0.0269$ ($p = 0.1534$) | **$p_{\text{LR}} = 0.0117$** (Có ý nghĩa thống kê cao). Bảo toàn thông tin đuôi phải $> 4\text{–}6\ \log_{10}$, khắc phục hoàn toàn hiện tượng nén ước lượng do cắt cụt ngưỡng đếm đĩa thạch. |
| **2. Gaussian Tobit MLE 2 Nhóm Toàn kho (Mục tiêu 1)**<br>`log10_reduction ~ is_solid_offsite` | $N = 22$<br>($11\text{ vs }11$; gồm 2 bài LOD) | • **$\text{LR }\chi^2(1) = 15.25$**<br>• Cox–Snell $R^2_{\text{CS}} = \mathbf{0.500}$ | • **$\hat{\beta}_{\text{rắn}} = -2.687\ \log_{10}$**<br>(Wald $p = 3.44 \times 10^{-6}$) | **$p_{\text{LR}} = 9.44 \times 10^{-5}$**. Nhất quán tuyệt đối với kiểm định phi tham số sống còn Log-Rank ($\chi^2 = 14.90, p = 0.0001$). |
| **3. OLS Đa biến Cắt cụt (Mô hình đối chứng bỏ 2 bài LOD)**<br>Chỉ chạy trên 14 bài không bị chặn | $N = 14$<br>($\text{df}_{\text{resid}} = 10$) | • **$R^2 = 0.371$**<br>• **$R^2_{\text{adj}} = 0.182$**<br>• Cohen's $f^2 = 0.590$ | • **$\hat{\beta}_{\text{rắn}} = -1.7205$** ($\text{SE} = 0.7659$, $p_{\text{OLS}} = 0.0485$, $p_{\text{HC3}} = 0.0407$)<br>• Mọi $\text{VIF} \in [1.02, 1.12]$ | $F(3, 10) = 1.97,\ p = 0.1832$ (Mất ý nghĩa tổng thể $F$ khi bỏ 2 bài hiệu lực cao chạm trần LOD; minh họa trực tiếp sai số cắt cụt $0.278\ \log_{10}$). |
| **4. OLS Trực giao 5 Nhân tố Nội bài `P02` (Thịt gà $L_9$)**<br>Nhiệt độ, Thời gian, Độ dày, Chủng khuẩn, Loại mô | $N = 36$ ô sạch<br>($k = 18$ khối, $\text{df}_{\text{resid}} = 30$) | • **$R^2 = 0.908$** ($90.8\%$ phương sai)<br>• **$R^2_{\text{adj}} = 0.892$**<br>• **$\text{VIF} = 1.000$** cho cả 5 biến | • RMSE $\approx 0.040\ \log_{10}$ (trên SD tổng $0.132\ \log_{10}$)<br>• Da thô $+0.181\ \log_{10}$; Độ dày $+0.079/\text{mm}$; *E. coli* $+0.071\ \log_{10}$; Nhiệt độ $+0.0026/^\circ\text{C}$ | **$F(5, 30) = 58.89,\ p = 1.33 \times 10^{-14}$**. Độ khớp cơ chế nội bài cực cao nhờ thiết kế trực giao sạch sau khi loại bỏ 8 ô lỗi nhân bản bảng in. |
| **5. OLS Cơ chế Hóa lý RONS Nội bài `P10` (Vỏ trứng 2 đầu phun)**<br>Hồi quy theo nồng độ $\text{H}_2\text{O}_2$, thời gian & thông số lý hóa | $N = 15$ cấu hình<br>($\text{df}_{\text{resid}} = 11$) | • **$R^2 = 0.846$** ($84.6\%$ phương sai)<br>• Kết hợp ANOVA 2 nhân tố ($N=24$): **$\eta_p^2 = 0.856$** | • $\text{H}_2\text{O}_2$: **$\hat{\beta} = +0.069\ \log_{10}/(\text{mg/L})$** ($p_{\text{HC3}} = 0.0029$)<br>• Thời gian tiếp xúc: $p_{\text{HC3}} < 0.0001$ | Giải thích xuất sắc động lực hóa lý trực tiếp; tương tác $\text{jets} \times \text{volume}$ đạt $F(3, 14) = 27.78,\ p = 3.74 \times 10^{-6}$. |

### **1.2. Hiệu năng Phân loại Ngưỡng Khử nhiễm Thực tiễn ($\ge 3.0\ \log_{10}\text{ CFU} \equiv 99.9\%$, $N = 22$)**

Xét quy tắc phân tầng chế độ – nền mẫu (`matrix_group`: Nhóm 1 Huyền phù lỏng / Rửa tại chỗ dự báo **Đạt chuẩn $\ge 3.0\ \log_{10}$** vs. Nhóm 2 Thực phẩm rắn tạo sẵn dự báo **Không đạt chuẩn $< 3.0\ \log_{10}$**) đối chiếu với trạng thái thực tế `achieved_3log` trên toàn bộ $N = 22$ nghiên cứu độc lập:

* **Ma trận Nhầm lẫn (Confusion Matrix, $N = 22$):**
  * **True Positive ($\text{TP} = 10$):** 10 nghiên cứu Nhóm 1 thực tế đạt $\ge 3.0\ \log_{10}$ (`P01`, `P04`, `P05`, `P08`, `P10`, `P14`, `P15` $\ge 4.0$, `P20`, `P21` $> 6.0$, `P26` $3.22$).
  * **False Positive ($\text{FP} = 1$):** 1 nghiên cứu Nhóm 1 không đạt mốc $3.0\ \log_{10}$ (`P11` [8] Mentheour & Machala, 2022 — nhánh PAW nhẹ $\text{pH} = 3.50$ được thiết kế làm nền phối hợp xung điện trường PEF, đạt $0.80\ \log_{10}$).
  * **True Negative ($\text{TN} = 9$):** 9 nghiên cứu thực phẩm rắn off-site thực tế thất bại dưới mốc $3.0\ \log_{10}$ (toàn bộ 9/9 bài thịt gà `P02`, cá chép `P33`, tôm thẻ `P35` và nông sản mang hệ vi sinh tự nhiên `P06`, `P24`, `P27`, `P29`, `P37`, `P38`, dao động $-0.01\text{ đến }2.49\ \log_{10}$).
  * **False Negative ($\text{FN} = 2$):** 2 nghiên cứu thực phẩm rắn off-site vượt mốc $3.0\ \log_{10}$ (`P28` dâu tây $3.13\ \log_{10}$ và `P30` xà lách $3.46\ \log_{10}$ — cả hai đều là bề mặt nông sản trơn gây nhiễm nhân tạo rửa bằng PAW rất axit $\text{pH} \le 2.8$ trong $10\text{–}15\text{ phút}$).

| Chỉ số Chẩn đoán / Phân loại | Công thức & Tỷ số Quan sát | Giá trị Điểm (%) | Khoảng Tin cậy Chính xác 95% (Clopper–Pearson / Woolf 95% CI) | Ý nghĩa Thực tiễn Vi sinh & Công nghệ Thực phẩm |
| :--- | :---: | :---: | :---: | :--- |
| **Độ nhạy (Sensitivity / Recall)** | $\frac{\text{TP}}{\text{TP} + \text{FN}} = \frac{10}{12}$ | **83.33%** | $[51.59\%,\ 97.91\%]$ | $83.3\%$ tổng số nghiên cứu đạt hiệu lực diệt khuẩn $\ge 99.9\%$ trong toàn y văn thuộc về chế độ lỏng hoặc phóng điện tại chỗ. |
| **Độ đặc hiệu (Specificity)** | $\frac{\text{TN}}{\text{TN} + \text{FP}} = \frac{9}{10}$ | **90.00%** | $[55.50\%,\ 99.75\%]$ | $90.0\%$ các ca thất bại dưới mốc $3.0\ \log_{10}$ rơi đúng vào nhóm thực phẩm rắn dùng PAW tạo sẵn. |
| **Giá trị Dự báo Dương (PPV)**<br>*(Tỷ lệ đạt chuẩn của Nhóm 1)* | $\frac{\text{TP}}{\text{TP} + \text{FP}} = \frac{10}{11}$ | **90.91%** | $[58.72\%,\ 99.77\%]$ | Xác suất đạt chuẩn khử nhiễm $\ge 3.0\ \log_{10}$ khi xử lý trong huyền phù lỏng hoặc rửa tại chỗ *in-situ* lên tới $90.9\%$. |
| **Giá trị Dự báo Âm (NPV)**<br>*(Tỷ lệ dưới chuẩn của Nhóm 2)* | $\frac{\text{TN}}{\text{TN} + \text{FN}} = \frac{9}{11}$ | **81.82%** | $[48.22\%,\ 97.72\%]$ | Khi áp dụng PAW tạo sẵn lên thực phẩm rắn, có tới **$81.8\%$ xác suất không đạt** ngưỡng khử nhiễm $3.0\ \log_{10}$ ($100\% = 9/9$ nếu là thịt, thủy sản hoặc rau củ tự nhiên!). |
| **Độ chính xác tổng thể (Accuracy) & $F_1$-score** | $\text{Acc} = \frac{19}{22}$<br>$F_1 = \frac{2\text{TP}}{2\text{TP}+\text{FP}+\text{FN}} = \frac{20}{23}$ | **86.36%**<br>($F_1 = \mathbf{86.96\%}$) | $\text{Acc } 95\%\text{ CI}:$<br>$[65.09\%,\ 97.09\%]$ | Phân tách nhị phân mạnh giữa hai chế độ nền mẫu trên toàn bộ 22 nghiên cứu độc lập. |
| **Tỷ số chênh (Odds Ratio — OR) & Cramér's $V$** | $\text{OR} = \frac{10 \times 9}{1 \times 2} = 45.0$<br>$V = \sqrt{11.733 / 22}$ | **$\text{OR} = 45.00$**<br>**$V = 0.730$** | $\text{OR } 95\%\text{ CI (Woolf)}:$<br>$[3.47,\ 584.34]$<br>($\text{RR} = 5.00$) | Fisher's Exact **$p = 0.0019$**; Pearson $\chi^2 = 11.73$ ($p = 0.0006$; tần số kỳ vọng nhỏ nhất $E_{\min} = 5.00$). Cơ hội đạt mốc $3\ \log_{10}$ ở Nhóm 1 gấp **45 lần** (tỷ lệ đạt gấp **5 lần**) so với Nhóm 2. |

---

## **2. Lượng hóa Độ bất định, Độ ổn định LOSO & Hiệu chuẩn Mô hình (Uncertainty, Stability & Calibration)**

### **2.1. Khoảng Tin cậy 95% Giải tích & Bootstrap Phi tham số (`random_seed = 42`)**

Mọi ước lượng điểm trong dự án đều đi kèm khoảng tin cậy $95\%$ được tính toán và kiểm chứng trực tiếp trong [`notebooks/03_inference_and_tobit.ipynb`](../notebooks/03_inference_and_tobit.ipynb):

| Đại lượng / Tham số Ước lượng | Ước lượng Điểm | Sai số chuẩn (SE) | Khoảng Tin cậy 95% Giải tích (Analytic 95% CI) | Khoảng Tin cậy / Biên độ Kiểm chứng Phi tham số (Bootstrap / LOSO) |
| :--- | :---: | :---: | :---: | :--- |
| Trung bình Nhóm 1 Lỏng/Tại chỗ ($n_1 = 9$, không bị chặn) | $+3.828\ \log_{10}$ | $0.500\ \log_{10}$ | $[2.674,\ 4.982]$ ($t_{8}$) | Đồng bộ phân vị Bootstrap $B=10{,}000$ trong `03_inference_and_tobit.ipynb` |
| Trung bình Nhóm 2 Thực phẩm rắn off-site ($n_2 = 11$) | $+1.514\ \log_{10}$ | $0.335\ \log_{10}$ | $[0.768,\ 2.261]$ ($t_{10}$) | Đồng bộ phân vị Bootstrap $B=10{,}000$ trong `03_inference_and_tobit.ipynb` |
| Độ chênh lệch hiệu lực 2 nhóm ($\Delta\bar{Y} = \bar{Y}_1 - \bar{Y}_2$, $N = 20$) | **$+2.313\ \log_{10}$** | $0.602\ \log_{10}$ | **$[1.026,\ 3.601]$** (Welch $\text{df} = 14.46$) | **Bootstrap 95% CI ($B = 10{,}000$, `random_seed = 42`):** **$[1.159,\ 3.414]$** (không chứa $0$); Cohen's $d = 1.78$ |
| Hệ số nền rắn Tobit MLE đa biến ($\hat{\beta}_{\text{rắn}}$, $N = 16$) | **$-1.9984\ \log_{10}$** | $0.6785\ \log_{10}$ | **$[-3.3282,\ -0.6686]$** (Wald $95\%\text{ CI}$) | **LOSO 16 vòng:** $\hat{\beta}_{\text{rắn}} \in \mathbf{[-2.331,\ -1.787]}$, mọi vòng Wald $p \le 0.0148$ |
| Hệ số chặn Tobit MLE ($\hat{\beta}_0$, $N = 16$) | $+5.0426\ \log_{10}$ | $1.9569\ \log_{10}$ | $[+1.2071,\ +8.8781]$ | Wald $p = 0.0100$ |
| Hệ số độ axit `pH` Tobit MLE ($\hat{\beta}_{\text{pH}}$, $N = 16$) | $-0.5553\ \log_{10}/\text{pH}$ | $0.6275$ | $[-1.7852,\ +0.6746]$ | Wald $p = 0.3762$ (dấu âm đúng chiều lý thuyết: pH thấp $\rightarrow$ diệt khuẩn cao) |
| Hệ số thời gian `contact_time_min` Tobit MLE ($\hat{\beta}_{t}$, $N = 16$) | $+0.0269\ \log_{10}/\text{phút}$ | $0.0189$ | $[-0.0101,\ +0.0639]$ | Wald $p = 0.1534$ (dấu dương đúng chiều động học tiếp xúc) |
| Hệ số nền rắn OLS cắt cụt ($\hat{\beta}_{\text{rắn, OLS}}$, $N = 14, \text{df} = 10$) | $-1.7205\ \log_{10}$ | $0.7659\ \log_{10}$ | $[-3.4270,\ -0.0140]$ ($t_{10}$) | **LOSO 14 vòng:** $\hat{\beta}_{\text{rắn}} \in [-2.079,\ -1.406]$; $p_{\text{OLS}} = 0.0485,\ p_{\text{HC3}} = 0.0407$ |
| Ghép cặp `P02`: *E. coli* vs *S. aureus* ($k = 18$ khối) | $+0.071\ \log_{10}$ | $0.0094\ \log_{10}$ | $[+0.051,\ +0.091]$ ($t_{17}$) | Đồng nhất dấu dương ở **18/18 cặp** ($100\%$); Wilcoxon $p = 0.00019$ |
| Ghép cặp `P02`: Da gà thô vs Mô cơ gà ($k = 18$ khối) | $+0.181\ \log_{10}$ | $0.0155\ \log_{10}$ | $[+0.148,\ +0.214]$ ($t_{17}$) | Đồng nhất dấu dương ở **18/18 cặp** ($100\%$); Wilcoxon $p = 7.63 \times 10^{-6}$ |
| Ghép cặp `P10`: 2 đầu phun vs 1 đầu phun ($k = 12$ cặp) | $+1.518\ \log_{10}$ | $0.4246\ \log_{10}$ | $[+0.584,\ +2.453]$ ($t_{11}$) | Paired $t = 3.57$; Wilcoxon $p = 0.0049$ |

### **2.2. Đánh giá Độ ổn định Rút từng Nghiên cứu (LOSO Jackknife Stability)**

Ở cỡ mẫu tổng hợp nghiên cứu $N = 16$, nguy cơ lớn nhất của hồi quy là một điểm dị biệt đơn lẻ (*high-leverage study*) quyết định toàn bộ độ dốc. Quy trình kiểm chứng chéo **Leave-One-Study-Out (LOSO)** loại bỏ lần lượt từng bài báo $i \in \{1,\dots,16\}$ và ước lượng lại toàn bộ mô hình Tobit MLE cho thấy:
* Hệ số suy giảm hiệu lực trên nền thực phẩm rắn $\hat{\beta}_{\text{rắn}}$ giữ **dấu âm tuyệt đối trong cả 16/16 vòng**, chỉ dao động trong dải rất hẹp **$[-2.331,\ -1.787]\ \log_{10}\text{ CFU}$** (biên độ lệch tối đa so với ước lượng gốc $-1.998\ \log_{10}$ chỉ là $-0.333$ và $+0.211\ \log_{10}$).
* Giá trị kiểm định Wald trong mọi vòng LOSO đều thỏa mãn **$p \le 0.0148 < 0.05$**.
* Ngay cả khi loại bỏ nghiên cứu vỏ trứng dùng pH chuyển bảng (`P05`, còn $N = 15$), mô hình Tobit vẫn giữ $\text{LR }p = 0.0164$ và $\hat{\beta}_{\text{rắn}} = -1.949\ \log_{10}$ ($p = 0.0081$). Điều này chứng minh hiệu ứng suy giảm $\approx 2.0\ \log_{10}$ là quy luật cấu trúc bền vững của toàn kho dữ liệu.

### **2.3. Chẩn đoán Phần dư & Hiệu chuẩn Thực nghiệm (Residual Diagnostics & Calibration Assessment)**

1. **Chẩn đoán giả định phần dư hồi quy (Residual Diagnostics):**
   * **Mô hình cấp bài ($N = 14$ OLS):** Phần dư thỏa mãn tốt phân phối chuẩn (**Shapiro–Wilk $p = 0.473 > 0.05$**) và phương sai đồng nhất (**Breusch–Pagan $p = 0.748 > 0.05$**); đa cộng tuyến rất thấp ($\text{VIF}_{\text{pH}} = 1.117$, $\text{VIF}_{\text{time}} = 1.102$).
   * **Mô hình nội bài `P02` ($N = 36$ OLS trực giao):** Không có bất kỳ vi phạm nào về chuẩn phần dư (**Shapiro–Wilk $p = 0.1656$**) hay phương sai thay đổi (**Breusch–Pagan $p = 0.6099$**), với thiết kế trực giao hoàn hảo $\text{VIF} = 1.000$ trên cả 5 nhân tố.
   * **Mô hình nội bài `P10` ($N = 15$ OLS hóa lý) & `P05` ($k = 8$ bảo quản):** Tại `P10`, đường dự báo theo nồng độ $\text{H}_2\text{O}_2$ và thời gian tiếp xúc bám sát quan sát thực nghiệm ($R^2 = 0.846$) và được bảo vệ thêm bằng sai số chuẩn vững $\text{HC3}$. Tại `P05`, chẩn đoán $\text{VIF}$ phát hiện kịp thời hiện tượng đa cộng tuyến giữa thế oxy hóa–khử ORP và các chỉ số axit khi bảo quản qua 24 giờ ($\text{VIF}_{\text{ORP}} = 5.33 > 5.0$), giúp nhóm chuyển sang diễn giải suy giảm song hành ($r = 0.720, p = 0.044$) thay vì diễn giải sai lệch hệ số hồi quy riêng phần.
2. **Đánh giá Hiệu chuẩn theo Phân tầng & Xác suất Tiềm ẩn (Stratum & Latent-Probability Calibration):**
   * Tại cấu hình chuẩn tham chiếu $\text{pH} = 2.8$ và thời gian tiếp xúc $\text{Time} = 10\text{ phút}$ (minh họa trên Hình 4B báo cáo), kỳ vọng biến tiềm ẩn của mô hình Tobit MLE là:
     $$\hat{Y}^*_{\text{Lỏng/Tại chỗ}}(\text{pH}=2.8, t=10) = 5.0426 - 0.5553(2.8) + 0.0269(10) = \mathbf{3.757\ \log_{10}}$$
     $$\hat{Y}^*_{\text{Rắn off-site}}(\text{pH}=2.8, t=10) = 3.757 - 1.9984 = \mathbf{1.758\ \log_{10}}$$
   * Từ phân phối chuẩn tiềm ẩn $\mathcal{N}(\hat{Y}^*, \hat{\sigma}^2 = 1.247^2)$, **xác suất hiệu chuẩn dự báo đạt mốc khử nhiễm $\ge 3.0\ \log_{10}$** là:
     * Nhóm Lỏng/Tại chỗ: $\hat{P}(Y^* \ge 3.0 \mid \text{pH}=2.8, t=10) = 1 - \Phi\!\left(\frac{3.0 - 3.757}{1.247}\right) = \Phi(+0.607) = \mathbf{72.8\%}$ (và tăng lên **$> 84\%$** khi $\text{pH} \le 2.3$ hoặc thời gian $\ge 20\text{ phút}$), khớp chặt chẽ với tỷ lệ đạt mốc thực tế $90.9\%$ ($10/11$) toàn kho (nơi nhiều bài ống nghiệm đạt $\text{pH} \approx 2.0\text{–}2.5$).
     * Nhóm Thực phẩm rắn off-site: $\hat{P}(Y^* \ge 3.0 \mid \text{pH}=2.8, t=10) = 1 - \Phi\!\left(\frac{3.0 - 1.758}{1.247}\right) = 1 - \Phi(+0.996) = \mathbf{16.0\%}$ (và giảm xuống **$< 8\%$** ở $\text{pH} = 3.5$), **hiệu chuẩn cực kỳ sát với tỷ lệ quan sát thực nghiệm $18.2\%$ ($2/11$ bài)**!
   * **Giải thích sinh học của phần dư dương trên nền rắn:** Hai nghiên cứu duy nhất nằm ở đuôi phải phân phối nhóm rắn vượt mốc $3.0\ \log_{10}$ (`P28` dâu tây $3.13\ \log_{10}$ và `P30` xà lách $3.46\ \log_{10}$) không phải nhiễu ngẫu nhiên mà đều hội tụ đúng điều kiện biên thuận lợi nhất của phương trình Tobit: $\text{pH} \le 2.8$, thời gian rửa $10\text{–}15\text{ phút}$, và bề mặt biểu bì nông sản trơn được **gây nhiễm nhân tạo** vi khuẩn thuần chủng chưa kịp hình thành màng sinh học (*biofilm*) sâu hay tiết dịch đạm trung hòa RONS. Ngược lại, 100% ($9/9$) nghiên cứu trên thịt, cá, tôm giàu protein/lipid (`P02`, `P33`, `P35`) và rau củ mang hệ vi sinh tự nhiên (`P06`, `P24`, `P27`, `P29`, `P37`, `P38`) đều nằm dưới $2.50\ \log_{10}$, khớp hoàn toàn với vùng dự báo trung tâm của mô hình.

---

## **3. Đánh giá Rủi ro Y sinh – An toàn Thực phẩm & Giới hạn Phương pháp (Biomedical / Food-Safety Risk Assessment & Limitations)**

### **3.1. Diễn giải Hậu quả Y tế Công cộng của Sai lầm Phân loại (False Positive vs. False Negative)**

Trong kỹ thuật khử khuẩn thực phẩm và kiểm soát nhiễm khuẩn y sinh, việc áp dụng sai kết quả mô hình thống kê dẫn đến hai loại rủi ro bất đối xứng rõ rệt:

> [!CAUTION]
> **Rủi ro Dương tính Giả về Hiệu lực Khử nhiễm (False Positive Efficacy — Đánh giá quá cao khả năng diệt khuẩn của PAW):**  
> * **Bản chất sai lầm:** Ngoại suy trực tiếp kết quả diệt khuẩn $4.0\text{–}6.0+\ \log_{10}$ trong ống nghiệm huyền phù lỏng để thiết kế dây chuyền ngâm rửa **PAW tạo sẵn (off-site)** cho thịt gia cầm, thủy sản phi-lê hoặc rau mầm ăn sống mà không thẩm định lại sự tiêu hao RONS trên nền hữu cơ.  
> * **Hậu quả Y sinh & Dịch tễ:** Khi axit amin tự do, protein cơ, lipid và dịch tiết mô trên bề mặt thịt gà (`P02`: chỉ giảm $0.245\ \log_{10}$!), cá chép (`P33`) hay khe nhám giá đỗ (`P29`) trung hòa tức thời $\text{H}_2\text{O}_2$, $\text{O}_3$ và $\text{ONOOH}$, mật độ mầm bệnh thực tế chỉ giảm dưới $1.0\text{–}1.5\ \log_{10}\text{ CFU/g}$. Lượng vi khuẩn sống sót còn lại của ***Salmonella* Enteritidis / Typhimurium**, ***Escherichia coli* sinh độc tố Shiga (STEC)**, ***Listeria monocytogenes*** hoặc ***Staphylococcus aureus* sinh độc tố ruột** vẫn vượt xa liều gây nhiễm tối thiểu (*minimum infectious dose*, đôi khi chỉ $10^1\text{–}10^3\text{ CFU}$ với *Salmonella* hoặc STEC), dẫn tới **ngộ độc thực phẩm hàng loạt, nhiễm khuẩn huyết đường tiêu hóa ở trẻ nhỏ/người suy giảm miễn dịch và thu hồi lô hàng**.

> [!WARNING]
> **Rủi ro Âm tính Giả về Hiệu lực Khử nhiễm (False Negative Efficacy — Loại bỏ oan các giao thức PAW thực sự hiệu quả):**  
> * **Bản chất sai lầm:** Nhìn vào mức trung bình thấp của nhóm thực phẩm rắn gộp chung ($1.514\ \log_{10}$) rồi kết luận công nghệ PAW hoàn toàn vô hiệu ngoài ống nghiệm, bỏ qua các cấu hình công nghệ đúng cơ chế như **phóng điện tại chỗ *in-situ* đa đầu phun** trên vỏ trứng (`P05` đạt $3.63\ \log_{10}$; `P10` 2 đầu phun giữ vững $2.73\text{–}3.70\ \log_{10}$ cả ở bồn $1000\text{ mL}$), xử lý bề mặt trơn ở $\text{pH} \le 2.8$ (`P28`, `P30`) hoặc phối hợp PAW + siêu âm (`P02`, `P27`).  
> * **Hậu quả Y tế & Môi trường:** Doanh nghiệp tiếp tục lệ thuộc vào dung dịch khử trùng **clo nồng độ cao (NaOCl $100\text{–}200\text{ ppm}$)**, làm phát sinh **phụ phẩm khử trùng gốc halogen gây đột biến/ung thư (DBPs)** như trihalomethanes (THMs), haloacetic acids (HAAs) và chloramines trên thực phẩm, gây kích ứng hô hấp nghề nghiệp cho công nhân nhà máy và độc tính sinh thái nguồn nước thải.

**Nguyên tắc Thiết kế An toàn Bất đối xứng:** Giữa hai loại sai lầm, **Dương tính giả về hiệu lực khử nhiễm nguy hiểm trực tiếp đến tính mạng và an toàn vi sinh cấp tính hơn Âm tính giả**. Vì vậy, mô hình Tobit MLE của dự án buộc phải đóng vai trò "hàng rào cảnh báo sớm": mặc định trừ hao khoảng phạt nền mẫu **$-1.998\ \log_{10}$** (cận dưới $95\%\text{ CI}$ lên tới **$-3.328\ \log_{10}$**) bất cứ khi nào chuyển từ ống nghiệm sang thực phẩm rắn dùng PAW tạo sẵn.

### **3.2. Bốn Giới hạn Phương pháp luận Cốt lõi & Phạm vi Áp dụng (Methodological Limitations)**

1. **Hiện tượng đồng biến giữa độ phức tạp nền thực phẩm rắn và chế độ PAW tạo sẵn (*Matrix–Mode Collinearity*):** Trong y văn Open Access hiện tại ($N = 22$), cả 11 nghiên cứu thực phẩm rắn (thịt, cá, tôm, rau quả) đều sử dụng PAW tạo sẵn (*off-site*), trong khi 2 nghiên cứu rửa bề mặt rắn tại chỗ (*in-situ*) đều thực hiện trên vỏ trứng trơn (`P05`, `P10`). Do chưa có thực nghiệm phóng điện *in-situ* trực tiếp trên thịt hoặc rau nhám trong kho dữ liệu, hệ số $\hat{\beta}_{\text{rắn}} = -1.998\ \log_{10}$ phản ánh **tác động gộp của nền hữu cơ rắn + sự thiếu hụt gốc RONS sống ngắn do chế độ off-site**, chưa tách rời nhân quả thuần túy từng phần nếu không có thực nghiệm giai thừa chéo mới.
2. **Tính không đồng nhất của loại đối chứng nền (*Baseline Comparator Heterogeneity*):** Kho 22 bài bao gồm cả các nghiên cứu đối chiếu với mẫu rửa nước vô trùng/PBS ($N = 13$) và các nghiên cứu đối chiếu với mẫu thô ban đầu chưa rửa ($N = 9$). Nhóm đã kiểm soát rủi ro này bằng hai kịch bản độ nhạy tiền định S4a ($7\text{v}6$, Welch $p = 0.0444$) và S4b ($7\text{v}5$, Welch $p = 0.0292$, MW $p = 0.0480$), xác nhận sự sụt giảm hiệu lực trên thực phẩm rắn vẫn giữ ý nghĩa thống kê khi tách riêng đối chứng nước/PBS, song cỡ mẫu tập con giảm làm khoảng tin cậy rộng hơn.
3. **Khuyết thiếu dữ liệu định lượng phổ RONS trên nhóm thực phẩm rắn (*Missing Solid-Matrix RONS Spectroscopy*):** Phần lớn các bài báo ứng dụng trên thực phẩm rắn chỉ đo `pH` và `orp_mv` mà không định lượng đồng bộ nồng độ $\text{H}_2\text{O}_2$, $\text{NO}_2^-$, $\text{NO}_3^-$ và $\text{O}_3$ (mg/L) trước và sau khi nhúng thực phẩm (cơ chế khuyết MAR theo chuyên ngành tạp chí). Do đó, phương trình hồi quy cơ chế RONS hiện mới xác lập được ở cấp nội bài `P10` ($k = 15, R^2 = 0.846$) và chưa thể đưa trực tiếp nồng độ $\text{H}_2\text{O}_2$ vào mô hình Tobit liên nghiên cứu $N = 16$.
4. **Sự hiện diện của bản thảo tiền công bố & tính khái quát hóa theo loài vi sinh:** Kho dữ liệu có 1 nghiên cứu bắt đầu từ bản thảo arXiv (`P04` [3], đã đối chiếu bản xuất bản chính thức trên *Water Research* `10.1016/j.watres.2024.122541`, và Kịch bản S1 loại `P04` cho thấy kết quả hoàn toàn không đổi với Welch $p = 0.0037$). Ngoài ra, quy luật vi khuẩn Gram âm nhạy cảm hơn Gram dương (*E. coli* vs *S. aureus*, $p = 0.00019$) được chứng minh chặt chẽ trên 18 khối mô gà của `P02`, nhưng cần thận trọng không ngoại suy máy móc cho mọi cấu hình PAW nhẹ (như `P11` [8] ở $\text{pH} = 3.50$ chỉ đạt $0.80\ \log_{10}$ ngay trong huyền phù lỏng) hoặc bào tử vi khuẩn (*Bacillus*, *Clostridium*) và nấm mốc sinh độc tố (như *Aspergillus flavus* tại `P26` [14], dù đạt $3.22\ \log_{10}$ trong huyền phù axit mạnh nhưng vẫn cần kiểm chứng riêng trên nền hạt/thực phẩm rắn).
