# TUYÊN BỐ SỬ DỤNG TRÍ TUỆ NHÂN TẠO (AI USAGE DECLARATION)

**Dự án:** Đánh giá định lượng các yếu tố lý hóa và vận hành quyết định hiệu quả bất hoạt vi sinh vật của nước hoạt hóa plasma (PAW): Phân tích thứ cấp và hồi quy kiểm duyệt từ 22 nghiên cứu độc lập  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*)  
**Trường / Viện:** Đại học Bách khoa Hà Nội (HUST) — Năm học 2026  
**Nhóm sinh viên thực hiện:**  
- Phạm Trường Giang — MSSV: `202414495`  
- Nguyễn Tiến Lộc — MSSV: `202414537`  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Phiên bản tài liệu:** `v1.0.0` (Tuân thủ Mục 4.1 — *Sổ tay Hướng dẫn Dự án Học phần*)

---

## 1. Cam kết Nguyên tắc Học thuật & Vai trò của Con người

Nhóm nghiên cứu cam kết tuân thủ nghiêm ngặt quy chuẩn trung thực khoa học của học phần: **Trí tuệ nhân tạo (AI) chỉ đóng vai trò trợ lý kỹ thuật, hỗ trợ lập trình và chuẩn hóa biểu mẫu; con người giữ quyền quyết định cuối cùng và chịu trách nhiệm 100% về tính xác thực của trích dẫn, số liệu thô, phương pháp thống kê và diễn giải y sinh/vi sinh thực phẩm.**

Không có bất kỳ con số thống kê, giá trị $p$-value, hệ số hồi quy $\beta$, khoảng tin cậy 95% CI hay trích dẫn DOI nào trong báo cáo được lấy trực tiếp từ văn bản sinh tự động của mô hình ngôn ngữ lớn (LLM). Toàn bộ kết quả định lượng đều được tính toán xác định (*deterministic*, `random_seed = 42`) từ tệp dữ liệu CSV đã kiểm toán thông qua các Jupyter Notebook Python có thể tái lập 100%.

---

## 2. Danh mục Công cụ AI & Hệ sinh thái Phần mềm Đã Sử dụng

| STT | Công cụ / Nền tảng | Phiên bản / Môi trường | Phạm vi & Mục đích sử dụng cụ thể | Mức độ can thiệp của con người |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Google Gemini / Antigravity Multi-Agent Workflow** | Antigravity IDE (2026) | Hỗ trợ xây dựng truy vấn Boolean trên OpenAlex API; sinh khung mã nguồn Python cho kiểm định thống kê 2 tầng & hàm hợp lý cực đại Gaussian Tobit MLE; tự động hóa trình bày slide thương hiệu HUST (`python-pptx`) và chuẩn hóa cấu trúc 8 biểu mẫu kho lưu trữ. | **Kiểm duyệt 100%:** Rà soát từng dòng code, đối chiếu công thức toán học của hàm log-likelihood bị chặn phải và kiểm tra thủ công toàn bộ đầu ra với PDF gốc. |
| 2 | **OpenAlex REST API & PDF Parser (`pypdf`)** | OpenAlex 2016–2026 / `pypdf 6.21.4` | Truy xuất siêu dữ liệu học thuật Open Access (DOI, tiêu đề, năm, giấy phép) qua 2 đợt tìm kiếm (26 bài đợt 1 + 14 bài thực phẩm rắn đợt 2 = 40 PDF toàn văn). | **Đối chiếu thủ công 100%:** Mở đọc trực tiếp từng bảng số liệu và đồ thị trong 40 tệp PDF gốc để quyết định loại trừ (15 bài), giữ nền (3 bài) và trích xuất định lượng (22 bài). |
| 3 | **Hệ sinh thái Thống kê Python (Non-LLM Deterministic)** | Python 3.11 (`.venv`): `scipy`, `statsmodels`, `pandas`, `numpy`, `matplotlib`, `seaborn` | Thực thi toàn bộ phép kiểm định chính thức: Shapiro–Wilk, Levene, Welch's $t$, Mann–Whitney $U$, Kruskal–Wallis + Holm, Fisher's Exact, Kaplan–Meier / Log-Rank / Peto–Prentice, Gaussian Tobit MLE, OLS + HC3 + VIF và kiểm định độ bền LOSO. | **Thiết kế & Xác thực:** Nhóm tự thiết lập Kế hoạch Phân tích Thống kê (SAP) trước khi chạy kiểm định nhằm ngăn chặn $p$-hacking. |
| 4 | **Công cụ Tạo Bảng & Slide Tự động (`xlsxwriter`, `openpyxl`, `python-pptx`)** | `python-pptx 1.0.2`, `xlsxwriter 3.3.1` | Chuyển đổi bảng tổng hợp tài liệu tham khảo, lịch trình 12 tuần và biểu đồ phân tích thành tệp Excel/PowerPoint chuẩn nhận diện Đại học Bách khoa Hà Nội. | **Hiệu đính trực quan:** Kiểm tra từng ô bảng, chỉ số dưới/trên ($\log_{10}$, $\text{H}_2\text{O}_2$, $\chi^2$), dấu trừ toán học (`−`) và bố cục đồ thị. |

---

## 3. Chi tiết Mục đích Sử dụng Theo Từng Giai đoạn Nghiên cứu

1. **Giai đoạn 1 — Hỗ trợ mở rộng chiến lược tìm kiếm và sàng lọc sơ bộ (Literature Screening Assistance):**
   - Sử dụng AI để gợi ý tổ hợp từ khóa tiếng Anh mở rộng cho nhóm thực phẩm rắn (*"plasma-activated water" AND ("chicken" OR "beef" OR "fish" OR "shrimp" OR "spinach" OR "lettuce" OR "strawberry" OR "sprouts" OR "tofu" OR "fresh-cut")*) nhằm khắc phục tình trạng mất cân bằng mẫu ở đợt 1 (khi chỉ có 3 nghiên cứu thực phẩm rắn).
   - Nhờ đợt tìm kiếm có mục tiêu thứ hai trên OpenAlex, nhóm nâng số nghiên cứu thực phẩm rắn từ 3 lên **11 bài**, tạo lập thiết kế cân bằng tự nhiên **11 Huyền phù/Tại chỗ vs 11 Thực phẩm rắn tạo sẵn ($N = 22$)** và mở khóa mô hình hồi quy đa biến cấp nghiên cứu ($N = 16$).
2. **Giai đoạn 2 — Gợi ý mã nguồn kiểm toán dữ liệu và mô hình hóa dữ liệu bị chặn (Code Generation for Censored Biostatistics):**
   - Yêu cầu AI viết hàm tối ưu hóa hợp lý cực đại (**Gaussian Right-Censored Tobit MLE**) bằng `scipy.optimize.minimize` / `statsmodels.base.model.GenericLikelihoodModel` kết hợp hàm mật độ chuẩn $\phi(\cdot)$ cho quan sát chính xác ($\delta_i = 1$) và phần bù hàm phân phối tích lũy chuẩn $1 - \Phi(\cdot)$ cho quan sát chạm trần giới hạn phát hiện LOD ($\delta_i = 0$ tại `P15` $\ge 4,0\ \log_{10}$ và `P21` $> 6,0\ \log_{10}$).
   - Sinh vòng lặp kiểm chứng chéo **Leave-One-Study-Out (LOSO)** 16 vòng cho Tobit MLE và 14 vòng cho OLS kèm sai số chuẩn vững HC3, VIF, kiểm định Peto–Prentice hoán vị và Summary One-Way ANOVA từ thống kê tóm tắt ($\bar{x}, s, n$) cho nghiên cứu `P05`.
3. **Giai đoạn 3 — Chuẩn hóa trực quan hóa khoa học, báo cáo và kiến trúc kho lưu trữ (Visualization & Reproducible Packaging):**
   - Hỗ trợ tinh chỉnh mã `matplotlib` xuất 5 hình vẽ độ phân giải 300 DPI (`fig01`..`fig05`), mã `python-pptx` dàn trang bộ slide báo cáo 15 trang theo chuẩn nhận diện HUST, và rà soát lỗi chính tả/thuật ngữ thống kê tiếng Việt trong hệ thống tài liệu `docs/01_*` đến `docs/08_*`.

*(Toàn bộ lịch sử prompt tiêu biểu, bối cảnh sử dụng và ghi chú hậu kiểm được lưu trữ đầy đủ trong thư mục [`../prompts/`](../prompts/README.md)).*

---

## 4. Quy trình Con người Kiểm chứng Đầu ra (Human Verification Protocol)

Để loại bỏ triệt để nguy cơ "ảo giác AI" (*AI hallucination*) và sai lệch phương pháp luận, nhóm áp dụng quy trình kiểm chứng 5 lớp bắt buộc trước khi đưa bất kỳ kết quả nào vào báo cáo:

### 4.1. Lớp 1 — Xác minh thủ công 100% PDF gốc và định danh DOI
- Kiểm tra trực tiếp liên kết `https://doi.org/...` của toàn bộ **22 nghiên cứu định lượng (`[1]`–`[22]`, mã `P01`–`P38`)** và **11 tài liệu nông học/tổng quan bổ trợ** trong `Phan_tich_tai_lieu_tham_khao_PAW.xlsx`.
- Đối với nghiên cứu `[3]` (`P04`, Wang et al., 2024), nhóm kiểm tra chéo cả bản thảo tiền công bố (`arXiv:2407.01035`) và bản xuất bản chính thức trên tạp chí *Water Research* (`10.1016/j.watres.2024.122541`), đồng thời thiết lập kịch bản độ nhạy loại bỏ `P04` ($N = 19$) trong Bảng A1 để chứng minh kết luận hoàn toàn không phụ thuộc vào bài này.

### 4.2. Lớp 2 — Kiểm toán bảng số liệu gốc & Phát hiện lỗi in ấn trong bài báo sơ cấp
- Khi đối chiếu thủ công Bảng thiết kế trực giao Taguchi $L_9$ trong bài báo thịt gà `[2]` (`P02`, Royintarat et al., 2020), nhóm phát hiện **8 ô dữ liệu da gà trơn bị tác giả/nhà xuất bản nhân bản nhầm từ cột khác do lỗi in ấn**, chỉ còn **36 ô sạch** hợp lệ tạo thành 18 cặp khối hoàn chỉnh (*E. coli* vs *S. aureus*; da thô vs cơ gà). Nếu giao phó hoàn toàn cho AI đọc bảng tự động mà không kiểm tra chéo thiết kế $L_9$, 8 ô trùng lặp này sẽ làm sai lệch kiểm định ghép cặp và hệ số $R^2$ của mô hình OLS nội bài.
- Tại nghiên cứu `[6]` (`P08`, Rotondo et al., 2025), nhóm rà soát phần *Materials and Methods* và **loại bỏ các dòng thử nghiệm bằng dung dịch $\text{H}_2\text{O}_2$ hóa học mô phỏng**, chỉ giữ lại các điều kiện phóng điện PAW vật lý thực sự để bảo toàn tính thuần khiết của biến can thiệp.

### 4.3. Lớp 3 — Xử lý chuẩn xác dữ liệu dưới ngưỡng phát hiện (`ND` / `LOD`)
- Các bài báo vi sinh thường ký hiệu `"ND"` (*Not Detected* — không phát hiện khuẩn lạc sống sót trên đĩa thạch) hoặc báo cáo mức giảm dạng bất đẳng thức ($\ge 4,0\ \log_{10}$ ở `P15` `[10]`; $> 6,0\ \log_{10}$ ở `P21` `[12]`).
- Nhóm tuyệt đối **không** cho phép AI gán `"ND" = 0` cho mức giảm hoặc thay thế tùy tiện bằng giá trị trung bình, cũng không xóa bỏ hoàn toàn hai bài hiệu lực cao nhất này khỏi phân tích chính. Thay vào đó, nhóm mã hóa tường minh cờ kiểm duyệt phải (`censored_right` / chỉ báo sự kiện $\delta$) để đưa vào kiểm định sống còn Log-Rank ($N = 22$) và hồi quy kiểm duyệt Gaussian Tobit MLE ($N = 16$).

### 4.4. Lớp 4 — Kiểm soát lặp giả (*Anti-Pseudoreplication Audit*)
- Kho dữ liệu chi tiết chứa **120 dòng điều kiện PAW đơn thuần**, nhưng phân bố rất lệch giữa các bài (riêng `P02` có 36 dòng, `P10` có 27 dòng, trong khi nhiều bài thực phẩm rắn chỉ có 1–3 dòng).
- Con người kiểm soát chặt quy tắc chọn **đúng 1 đại diện chuẩn/nghiên cứu** ở Tầng 1 ($N = 22$) theo tiêu chí tiền định (PAW mới tạo, đối chứng nước sạch/PBS khi tách được, cấu hình trung tâm/tối ưu của tác giả gốc) và chạy thêm **5 kịch bản đổi đại diện / tách nhóm đối chứng** để chứng minh không có hiện tượng chọn lọc số liệu có lợi (*cherry-picking*).

### 4.5. Lớp 5 — Đối chiếu chéo kết quả tính toán độc lập (Cross-Verification)
- Kiểm tra nghiệm tối ưu của hàm Gaussian Tobit MLE bằng cách: (i) kiểm tra đạo hàm gradient hội tụ về $0$ (`gtol < 1e-8`), (ii) kiểm chứng trường hợp không có điểm bị chặn ($\delta_i = 1\ \forall i$) hàm Tobit MLE tái tạo chính xác 100% nghiệm giải tích OLS và ước lượng phương sai cực đại $\hat{\sigma}^2_{\text{MLE}} = \text{RSS}/N$, và (iii) đối chiếu mọi con số giữa Notebook đầu ra, Bảng 1–4 & Bảng A1 trong Báo cáo DOCX/MD, bộ Slide HUST và Sổ đăng ký tuyên bố (`claims/CLAIM_REGISTER.md`).

---

## 5. Các Hạn chế và Sai sót Thực tế của AI Đã Được Nhóm Phát hiện & Khắc phục

Trong quá trình thực hiện dự án, nhóm đã ghi nhận và sửa chữa **5 lỗi điển hình của AI** — minh chứng cho sự cần thiết của quy trình kiểm duyệt con người:

| Mã lỗi | Sai sót / Hạn chế của AI khi gợi ý ban đầu | Rủi ro khoa học nếu không phát hiện | Biện pháp khắc phục của Nhóm nghiên cứu |
| :-: | :--- | :--- | :--- |
| **ERR-AI-01** | **Gộp chung 120 dòng điều kiện vào một phép kiểm định $t$-test / OLS duy nhất** ở bản nháp thăm dò đầu tiên. | Vi phạm nghiêm trọng giả định độc lập (*pseudoreplication*); bài `P02` (36 dòng) và `P10` (27 dòng) chiếm hơn 50% trọng số mẫu, làm sai lệch bậc tự do và thổi phồng ý nghĩa thống kê giả tạo. | Thiết kế lại **kiến trúc thống kê 2 tầng**: Tầng 1 khắt khe 1 quan sát/nghiên cứu ($N = 20$ / $N = 22$ / $N = 16$); Tầng 2 phân tích nội bài có chặn khối (`P02`, `P05`, `P10`). Chỉ giữ biểu đồ $N = 117$ ở mức trực quan thăm dò có cảnh báo rõ. |
| **ERR-AI-02** | **Đề xuất bỏ qua hoặc gán cứng cận dưới LOD** (`P15` = 4,0; `P21` = 6,0) như số đo liên tục thông thường trong hồi quy OLS. | Gây thiên kiến cắt cụt (*truncation/attenuation bias*): thực tế khi bỏ 2 bài LOD để chạy OLS ($N = 14$), hệ số nền rắn bị co nhỏ từ $-1,998$ xuống $-1,720\ \log_{10}$ và $p$ yếu đi từ $0,0032$ lên $0,0485$. | Xây dựng hàm hợp lý **Gaussian Tobit MLE bị chặn phải** ($N = 16$) kết hợp đường cong vượt ngưỡng **Kaplan–Meier / Log-Rank** ($N = 22$), đồng thời trình bày song song OLS ($N = 14$) để lượng hóa mức độ thiên kiến cắt cụt. |
| **ERR-AI-03** | **Không nhận diện được 8 ô trùng lặp lỗi in ấn trong bảng Taguchi $L_9$ của `P02` và các dòng $\text{H}_2\text{O}_2$ mô phỏng trong `P08`** khi trích xuất bảng PDF tự động. | Đưa dữ liệu nhiễu kỹ thuật và tác nhân hóa học không phải PAW vào mô hình, làm hỏng cấu trúc trực giao ($\text{VIF} = 1,000$) của `P02`. | Kiểm toán thủ công từng ô PDF gốc: loại bỏ 8 ô lỗi nhân bản ở `P02` (giữ đúng 36 ô sạch = 18 cặp trực giao hoàn hảo) và lọc bỏ hoàn toàn nghiệm thức $\text{H}_2\text{O}_2$ mô phỏng khỏi `P08`. |
| **ERR-AI-04** | **Nhầm lẫn chiều kiểm duyệt trong thư viện sinh tồn chuẩn (`lifelines` / `scipy`)** vốn mặc định thiết kế cho thời gian sống bị chặn phải dương nhưng cần đảo dấu hoặc kiểm tra xác suất vượt ngưỡng $P(Y > y)$. | Nếu truyền nhầm cờ sự kiện `event_observed` cho hai bài bị chặn phải (`P15`, `P21`), đường cong Kaplan–Meier và hàm log-likelihood sẽ tính ngược xác suất bị chặn thành sự kiện chính xác. | Viết kiểm thử đơn vị (*unit test*) kiểm chứng trực tiếp công thức toán học $\ell_i = \delta_i \ln\left[\frac{1}{\sigma}\phi\left(\frac{y_i - x_i'\beta}{\sigma}\right)\right] + (1-\delta_i)\ln\left[1 - \Phi\left(\frac{c_i - x_i'\beta}{\sigma}\right)\right]$ và kiểm tra dấu đạo hàm theo $c_i$. |
| **ERR-AI-05** | **Không phân biệt pH đo trực tiếp trong bể rửa trứng và pH chuyển từ bảng đặc trưng lý hóa riêng ở nghiên cứu `P05` `[4]`.** | Đưa biến giải thích pH có sai số đo lường tiềm ẩn vào hồi quy cấp nghiên cứu mà không kiểm tra độ nhạy. | Gắn cờ siêu dữ liệu rõ ràng cho pH chuyển bảng của `P05`, loại 2 dòng lưu trữ thiếu $X$ của `P01` khỏi thăm dò cấp điều kiện, và chạy riêng mô hình **Tobit độ nhạy bỏ `P05` ($N = 15$)** xác nhận $\beta_{\text{rắn}} = -1,949$ ($p = 0,0081$) vẫn bền vững. |

---

## 6. Xác nhận Bảo mật, Quyền riêng tư và Cấp phép Mở

- **Không rò rỉ dữ liệu nhạy cảm (PII/PHI):** Nghiên cứu sử dụng 100% dữ liệu thực nghiệm vi sinh vật trên môi trường nước và thực phẩm từ các công bố khoa học Open Access; hoàn toàn không chứa dữ liệu bệnh nhân hay thông tin cá nhân định danh.
- **Không lưu khóa bí mật:** Không có bất kỳ API key, token đăng nhập hay thông tin xác thực cá nhân nào được nhúng trong mã nguồn, notebook hoặc lịch sử prompt.
- **Liên kết hồ sơ Prompt Logs:** Xem toàn bộ chi tiết các phiên làm việc với AI tại [`../prompts/README.md`](../prompts/README.md).
