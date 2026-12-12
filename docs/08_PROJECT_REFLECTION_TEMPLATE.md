# **BIỂU MẪU 08: TỔNG KẾT DỰ ÁN, BÀI HỌC KINH NGHIỆM & ĐỊNH HƯỚNG PHÁT TRIỂN (PROJECT REFLECTION & FUTURE DIRECTIONS)**

**Đề tài:** Đánh giá Định lượng Các Yếu tố Lý hóa và Vận hành Quyết định Hiệu quả Bất hoạt Vi sinh vật của Nước Hoạt hóa Plasma (PAW): Phân tích Thứ cấp và Hồi quy Kiểm duyệt từ 22 Nghiên cứu Thực nghiệm Độc lập  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*) — Đại học Bách khoa Hà Nội (HUST, 2026)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Nhóm sinh viên thực hiện:** Phạm Trường Giang (MSSV: `202414495`) • Nguyễn Tiến Lộc (MSSV: `202414537`)

---

## **1. Các Bài học Kinh nghiệm Cốt lõi về Kỹ thuật & Phương pháp Luận Thống kê (Concrete Technical & Methodological Lessons Learned)**

Nhìn lại hành trình 12 tuần thực hiện dự án — từ giai đoạn khảo sát tài liệu sơ bộ đến khi hoàn thiện hệ thống 22 nghiên cứu độc lập sạch cùng quy trình hồi quy kiểm duyệt tái lập 100% — nhóm đã vượt qua 5 thách thức phương pháp luận thực tế mà các nghiên cứu tổng hợp dữ liệu thứ cấp rất dễ mắc phải:

### **1.1. Bài học 1: Tái định tâm Câu hỏi Nghiên cứu & Mở rộng Cỡ mẫu Thực phẩm Rắn ($3 \rightarrow 11$ Bài) để Đạt Lực Kiểm định $\ge 80\%$**

* **Thách thức ban đầu:** Trong 2 tuần đầu tiên (lưu vết tại bảng khảo sát sơ bộ [`reports/supplementary/Phan_tich_tai_lieu_tham_khao_PAW.xlsx`](../reports/supplementary/Phan_tich_tai_lieu_tham_khao_PAW.xlsx) và [`data/raw/paw_supplementary_agronomy_11.csv`](../data/raw/paw_supplementary_agronomy_11.csv)), nhóm khảo sát diện rộng ứng dụng PAW trên cả nảy mầm hạt giống nông học lẫn diệt khuẩn. Khi chuyển sang thu thập đợt 1 gồm 26 PDF toàn văn về khử khuẩn vi sinh từ OpenAlex, sau sàng lọc nghiêm ngặt chỉ còn lại **3 nghiên cứu trên thực phẩm rắn** đối chiếu với 9 nghiên cứu huyền phù/tại chỗ. Phân tích lực kiểm định tiền nghiệm cho thấy thiết kế lệch $9\text{ vs }3$ ($N = 12$) có ngưỡng hiệu ứng phát hiện tối thiểu quá cao (**Cohen's $d_{\text{MDES}} = 2.073$**), khiến kiểm định Kruskal–Wallis 3 tầng không đủ lực phân giải và hoàn toàn không thể chạy hồi quy đa biến hiệu chỉnh đồng thời `pH` cùng thời gian tiếp xúc.
* **Giải pháp & Kết quả đạt được:** Nhóm quyết định thu hẹp sắc bén câu hỏi về **nghịch lý suy giảm hiệu lực PAW trên thực phẩm rắn so với môi trường lỏng/tại chỗ**, đồng thời triển khai đợt truy xuất có mục tiêu thứ hai trên OpenAlex (+14 PDF thực phẩm rắn). Nhờ nâng nhóm thực phẩm rắn từ **$3$ lên $11$ nghiên cứu độc lập**, kho dữ liệu đạt trạng thái cân bằng hoàn hảo **$11\text{ vs }11$ ($N = 22$)**, kéo ngưỡng phát hiện tối thiểu xuống **$d_{\text{MDES}} = 1.332$** (đạt lực kiểm định thực tế **$94.7\%\text{–}96.3\%$** ở $N = 20$ và **$93.5\%$** cho kiểm định chính xác Fisher ở $N = 22$), mở khóa thành công kiểm định Kruskal–Wallis 3 tầng ($p = 0.0168$) và mô hình hồi quy đa biến Tobit MLE trên **$N = 16$ nghiên cứu** ($7$ cụm thực phẩm rắn đủ `pH` và thời gian).

### **1.2. Bài học 2: Triệt tiêu Bẫy "Lặp giả" (*Pseudoreplication*) Khi Gộp 120 Dòng Điều kiện về 22 Nghiên cứu Độc lập**

* **Sai lầm phổ biến phát hiện kịp thời:** Khi trích xuất xong 120 dòng điều kiện PAW đơn thuần, phản xạ tự nhiên ban đầu là đưa thẳng cả 120 dòng vào kiểm định $t$-test, bảng chéo $\chi^2$ và hồi quy tuyến tính để có "cỡ mẫu lớn $N = 120$". Tuy nhiên, kiểm toán cấu trúc cụm chỉ ra rằng riêng một bài thịt gà `P02` [2] đóng góp tới **36 dòng** (toàn bộ đều có mức giảm rất thấp quanh $0.245\ \log_{10}$) và một bài vỏ trứng `P10` [7] đóng góp **27 dòng**. Gộp chung 120 dòng như các quan sát độc lập là lỗi **lặp giả kinh điển (*pseudoreplication*)**: nó đánh tráo biến thiên nội bài thành biến thiên liên bài, thổi phồng bậc tự do giả tạo, làm giá trị $p$ nhỏ đi hàng trăm lần một cách sai lệch và biến kết luận toàn y văn thành trung bình gia quyền của 2–3 bài báo nhiều bảng số liệu nhất.
* **Giải pháp kiến trúc 2 tầng:** Nhóm thiết kế lại toàn bộ quy trình thành **Kiến trúc Thống kê 2 Tầng tách biệt**:
  * *Tầng 1 (Suy luận liên nghiên cứu):* Mỗi bài báo chỉ đóng góp **1 đại diện chuẩn duy nhất** ($N = 22$), đi kèm hai kịch bản độ nhạy S2 (hoán đổi 4 đại diện) và S3 (hoán đổi 6 đại diện) chứng minh mọi lựa chọn đại diện hợp lý đều giữ nguyên kết luận ($p \le 0.0078$). Các thống kê cấp dòng ($N = 117$, $N = 68$) chỉ được trình bày kèm nhãn cảnh báo *thăm dò chưa hiệu chỉnh cụm*.
  * *Tầng 2 (Cơ chế nội bài):* Tận dụng trọn vẹn sức mạnh của 36 ô tại `P02` và 24 ô tại `P10` bằng các mô hình ghép khối/trực giao chuyên biệt (`Paired t`, `Wilcoxon`, `Balanced Two-Way Blocked ANOVA`, `Orthogonal OLS` với `Cluster-Robust SE`).

### **1.3. Bài học 3: Kiểm toán Pháp y Dữ liệu Gốc — Phát hiện 8 Ô Lỗi Nhân bản Bảng in tại `P02`, Tách $\text{H}_2\text{O}_2$ Mô phỏng tại `P08` và Bẫy Giá trị "ND"**

* **Phát hiện lỗi in ấn trong bài báo gốc Q1 (`P02` [2]):** Trong quá trình đối chiếu chéo từng con số từ PDF bài *Scientific Reports* (2020) của Royintarat et al. (`P02`), nhóm phát hiện **8 ô dữ liệu ở nhánh da gà trơn (*smooth skin*) thực chất bị nhân bản y hệt do lỗi chế bản bảng in** từ khối thí nghiệm khác. Nếu nạp mù quáng bằng công cụ trích xuất tự động, thiết kế trực giao Taguchi bị méo lệch hoàn toàn. Sau khi loại bỏ chính xác 8 ô lỗi này, tập dữ liệu `P02` còn lại **36 ô sạch lồng trong 18 khối ghép cặp**, khôi phục tính trực giao toán học tuyệt đối với **$\text{VIF} = 1.000$ cho cả 5 biến** và giải thích tới **$90.8\%$ phương sai ($R^2 = 0.908$)**!
* **Loại trừ nghiệm thức giả PAW và nhánh đệm kiềm:** Nhóm đã đọc kỹ phần *Materials & Methods* của từng PDF để lọc bỏ các dòng dùng dung dịch $\text{H}_2\text{O}_2$ hóa học pha sẵn nhằm mô phỏng PAW tại `P08` [6], loại bỏ các bài/nhánh dùng đệm kiềm TRIS pH 7.3 triệt tiêu cơ chế axit của PAW, và tách riêng 2 dòng bảo quản thiếu thông số đầu vào $X$ tại `P01` [1] khỏi tập $N = 117$.
* **Xử lý nghiêm cẩn ký hiệu `"ND"` (*Not Detected*):** Thay vì mắc lỗi sơ đẳng là thay `"ND"` bằng số `0` trên đĩa thạch (điều sẽ biến mức giảm $\log_{10}$ thành một con số tùy ý phụ thuộc hoàn toàn vào mật độ cấy ban đầu $N_0$), nhóm mã hóa chính xác chúng thành các cận dưới kiểm duyệt phải (`P15` $\ge 4.0\ \log_{10}$; `P21` $> 6.0\ \log_{10}$) thông qua cờ `censored_right = 1`.

### **1.4. Bài học 4: Lượng hóa Cái giá của Việc Bỏ Dữ liệu Chạm Trần LOD (OLS $N = 14$ vs. Gaussian Tobit MLE $N = 16$)**

* Ban đầu nhóm dự định chỉ dùng hồi quy tuyến tính OLS cho Mục tiêu 2 bằng cách tạm bỏ hai bài chạm trần phát hiện (`P15` và `P21`). Tuy nhiên, việc triển khai song song **Right-Censored Gaussian Tobit MLE ($N = 16$)** và **OLS cắt cụt ($N = 14$)** đã mang lại bài học thống kê sâu sắc nhất của cả đồ án:
  * Khi dùng OLS bỏ đi 2 ca diệt khuẩn thành công nhất của nhóm huyền phù lỏng, độ lớn tác động bất lợi của nền thực phẩm rắn bị **co rút từ $-1.998\ \log_{10}$ ($p = 0.0032$) xuống còn $-1.720\ \log_{10}$ ($p = 0.0485$)**, kiểm định $F$ tổng thể của mô hình OLS rơi xuống vùng mất ý nghĩa ($F = 1.97, p = 0.1832$), và **lực kiểm định tụt dốc từ $83.78\%$ xuống $52.76\%$**.
  * Ngược lại, Tobit MLE tích hợp xác suất đuôi chuẩn $1 - \Phi\big((c_i - \mathbf{x}_i^\top\boldsymbol{\beta})/\sigma\big)$ trực tiếp vào hàm hợp lý, vừa khôi phục ước lượng không chệch, vừa giữ vững ý nghĩa thống kê qua toàn bộ **16/16 vòng kiểm chứng chéo LOSO** ($\hat{\beta}_{\text{rắn}} \in [-2.331, -1.787]$, mọi $p \le 0.0148$).

### **1.5. Bài học 5: Tối ưu hóa Quy trình Phối hợp Nhóm, Kiểm chứng Thủ công Chống Ảo giác AI & Tự động hóa Tái lập**

* **Phối hợp nhóm theo quy trình kiểm tra chéo (*Cross-Audit Workflow*):** Hai thành viên (Phạm Trường Giang và Nguyễn Tiến Lộc) phân chia rõ trách nhiệm giữa khai thác/chuẩn hóa dữ liệu hóa lý – vi sinh và lập trình kiểm định/mô hình hóa, nhưng áp dụng quy tắc **"mọi con số trích xuất từ PDF đều phải được người thứ hai kiểm chứng đối chiếu bảng gốc"** dưới sự định hướng phương pháp của TS. Trần Anh Vũ.
* **Kiểm soát chặt trợ lý AI:** AI hỗ trợ hiệu quả trong việc gợi ý khung mã Python tối ưu hàm hợp lý Tobit MLE, kiểm định hoán vị Peto–Prentice và chuẩn hóa trình bày báo cáo/slide thương hiệu HUST ([`scripts/generate_hust_paw_slides.py`](../scripts/generate_hust_paw_slides.py)). Tuy nhiên, nhóm trực tiếp phát hiện AI dễ nhầm lẫn giữa mức giảm của nhánh *PAW + Siêu âm* với nhánh *PAW đơn thuần*, hoặc mặc định xử lý giá trị `> 6.0` như số thực `6.0`. Quy trình bắt buộc xác minh thủ công 100% DOI, bảng số liệu PDF gốc và đóng băng thực thi qua 3 Jupyter Notebooks đánh số thứ tự (`random_seed = 42`) đã loại bỏ hoàn toàn sai số này.

---

## **2. Định hướng Phát triển Tiếp theo (Future Directions)**

Từ những kết quả và giới hạn phương pháp luận đã nhận diện rõ trong dự án, nhóm đề xuất 4 hướng phát triển tiếp nối có tính khả thi cao về cả thực nghiệm y sinh – thực phẩm lẫn mô hình hóa thống kê nâng cao:

### **2.1. Thiết kế Thực nghiệm Giai thừa Chéo Phóng điện *In-situ* Đa Đầu phun trên Thực phẩm Rắn Giàu Đạm**

* Để phá vỡ hoàn toàn thế đồng biến giữa *bản chất nền thực phẩm rắn* và *chế độ PAW tạo sẵn off-site* (Giới hạn 1 tại Biểu mẫu 06), bước thực nghiệm tiếp theo cần bố trí thiết kế giai thừa đầy đủ **$2 \times 2$ (`Chế độ phóng điện: In-situ 2 đầu phun vs. Off-site tạo sẵn` $\times$ `Nền mẫu: Thịt gia cầm / Thủy sản phi-lê vs. Nông sản bề mặt trơn`)** ở cùng mức công suất điện, thể tích bồn rửa ($500\text{–}1000\text{ mL}$) và nhiệt độ kiểm soát, đồng thời thử nghiệm nhánh phối hợp sóng siêu âm công suất nhẹ (*ultrasound-assisted in-situ PAW*) để tăng cường vận chuyển gốc RONS sống ngắn ($\text{ONOOH}, \cdot\text{OH}$) xuyên qua lớp màng nhầy protein và khe nhám biểu bì.

### **2.2. Đề xuất Chuẩn Báo cáo Tối thiểu cho Thực nghiệm Vi sinh PAW (*Minimum Information Reporting Standard for PAW Decontamination*)**

* Nhằm khắc phục tình trạng khuyết thiếu dữ liệu RONS trên nhóm thực phẩm rắn (Giới hạn 3) và sự pha trộn loại đối chứng (Giới hạn 2), các nghiên cứu thực nghiệm PAW tương lai cần chuẩn hóa báo cáo bắt buộc 6 nhóm thông số trên mọi nghiệm thức:
  1. Song hành cả **hai nhóm đối chứng** (mẫu thô chưa rửa `untreated_raw` và mẫu rửa nước vô trùng/PBS `water_or_pbs` cùng thời gian khuấy trộn).
  2. Mật độ vi sinh cấy ban đầu ($\log_{10}\text{ CFU/g}$) và **giới hạn phát hiện định lượng chính xác (LOD)** của quy trình pha loãng cấy đĩa thạch.
  3. Phổ hóa lý đồng bộ đo ngay trước và ngay sau khi tiếp xúc thực phẩm: `pH`, `orp_mv`, độ dẫn điện ($\mu\text{S/cm}$), và nồng độ quang phổ/sắc ký của **$\text{H}_2\text{O}_2$, $\text{NO}_2^-$, $\text{NO}_3^-$, $\text{O}_3$** quy chuẩn về đơn vị $\text{mg/L}$ (hoặc $\mu\text{M}$).

### **2.3. Mở rộng Sang Mô hình Tuyến tính Hỗn hợp Kiểm duyệt Phân cấp (*Hierarchical Mixed-Effects Right-Censored Tobit & Biphasic Weibull Kinetics*)**

* Về mặt thống kê toán học, khi kho dữ liệu mở rộng lên $40\text{–}60$ nghiên cứu với chuẩn báo cáo đồng bộ, có thể nâng cấp từ kiến trúc 2 tầng rời rạc sang **Mô hình Hỗn hợp Đa mức Kiểm duyệt Phải (Multilevel / Hierarchical Right-Censored Tobit Model — ước lượng qua cầu phương Gauss–Hermite hoặc suy luận Bayes MCMC trong Stan/PyMC)**:
  $$Y_{ij}^* = \mathbf{x}_{ij}^\top\boldsymbol{\beta} + u_i + \varepsilon_{ij}, \qquad u_i \sim \mathcal{N}(0, \tau^2),\quad \varepsilon_{ij} \sim \mathcal{N}(0, \sigma^2)$$
  Mô hình này cho phép khai thác **toàn bộ $120+$ dòng điều kiện thực nghiệm cùng lúc** mà vẫn lượng hóa chính xác hệ số tương quan nội cụm ($\text{ICC} = \frac{\tau^2}{\tau^2 + \sigma^2}$, khử hoàn toàn lặp giả) và bảo toàn đồng thời mọi quan sát chạm trần LOD. Bên cạnh đó, có thể tích hợp hàm động học bất hoạt phi tuyến hai pha **Weibull / Biphasic Geeraerd** để mô hình hóa hiện tượng "đuôi sống sót" (*tailing effect*) do che chắn hữu cơ trên bề mặt thịt và rau mầm.

### **2.4. Chuyển giao Thành Học liệu Mở (Educational Case Study) & Công cụ Tính toán Liều Khử nhiễm Tham chiếu**

* Toàn bộ bộ dữ liệu sạch, từ điển dữ liệu chuẩn FAIR, quy trình kiểm toán lỗi nhân bản bảng in và mã nguồn so sánh trực quan `OLS cắt cụt vs. Gaussian Tobit MLE` đã được biên tập thành **Nghiên cứu Tình huống Giáo dục chuẩn mực** tại [`reports/CASE_STUDY_PAW_CENSORED_BIOSTATISTICS.md`](../reports/CASE_STUDY_PAW_CENSORED_BIOSTATISTICS.md). Học liệu này có thể tái sử dụng trực tiếp cho các khóa sinh viên tiếp theo của học phần *Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh* tại Đại học Bách khoa Hà Nội như một bài thực hành mẫu mực về **chống lặp giả** và **xử lý dữ liệu y sinh bị kiểm duyệt ngưỡng phát hiện (LOD)**.
