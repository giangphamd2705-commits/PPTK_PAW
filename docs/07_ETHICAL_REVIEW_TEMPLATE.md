# **BIỂU MẪU 07: ĐÁNH GIÁ ĐẠO ĐỨC NGHIÊN CỨU, CÔNG BẰNG MIỀN DỮ LIỆU & AN TOÀN TRIỂN KHAI (ETHICAL REVIEW, DOMAIN FAIRNESS & DEPLOYMENT SAFETY)**

**Đề tài:** Đánh giá Định lượng Các Yếu tố Lý hóa và Vận hành Quyết định Hiệu quả Bất hoạt Vi sinh vật của Nước Hoạt hóa Plasma (PAW): Phân tích Thứ cấp và Hồi quy Kiểm duyệt từ 22 Nghiên cứu Thực nghiệm Độc lập  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*) — Đại học Bách khoa Hà Nội (HUST, 2026)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Nhóm sinh viên thực hiện:** Phạm Trường Giang (MSSV: `202414495`) • Nguyễn Tiến Lộc (MSSV: `202414537`)

---

## **1. Quyền Riêng tư, Bản quyền Dữ liệu Mở & Bảo mật Kho Lưu trữ (Privacy, Data Governance & Repository Security)**

### **1.1. Xác minh Tình trạng Phi con người & Không chứa PII / PHI (GDPR, HIPAA & Nghị định 13/2023/NĐ-CP)**

Trong khoa học dữ liệu y sinh và vi sinh an toàn thực phẩm, kiểm toán quyền riêng tư là bước bắt buộc trước khi lưu trữ và công bố mở bộ dữ liệu trên GitHub. Nhóm đã rà soát toàn diện 40 tài liệu toàn văn thu thập ban đầu và 22 nghiên cứu định lượng chính thức (`P01`–`P38`, tương ứng tài liệu tham khảo `[1]`–`[22]`):

| Hạng mục Kiểm toán Quyền riêng tư & Đạo đức Sinh học | Trạng thái Xác minh | Bằng chứng & Cơ sở Pháp lý / Học thuật |
| :--- | :---: | :--- |
| **Đối tượng thử nghiệm trên người (*Human Subjects*)** | **Không có ($0/22$ bài)** | $100\%$ dữ liệu là thực nghiệm *in vitro* trên huyền phù vi sinh vật chuẩn (ATCC/NCTC/chủng phân lập phòng thí nghiệm) hoặc trên mẫu thực phẩm thương mại sau thu hoạch/giết mổ (ức/da gà bán lẻ, phi-lê cá chép, tôm thẻ, trứng vỏ thương phẩm, rau quả tươi). Không có thử nghiệm lâm sàng, không lấy mẫu bệnh phẩm từ bệnh nhân. |
| **Thông tin định danh cá nhân & Hồ sơ y tế bảo mật (PII / PHI)** | **$0\%$ rò rỉ (Zero PII/PHI)** | Tập dữ liệu chỉ chứa biến hóa lý (`pH`, `orp_mv`, nồng độ RONS, nhiệt độ, thể tích), mật độ khuẩn lạc $\log_{10}\text{ CFU}$ và siêu dữ liệu bài báo khoa học công khai (tên tác giả công bố, năm, DOI). Do không chứa dữ liệu cá nhân con người, dự án nằm ngoài phạm vi điều chỉnh dữ liệu bệnh nhân của **HIPAA Safe Harbor (18 định danh PHI)**, **GDPR (Recital 26)** và **Nghị định 13/2023/NĐ-CP** về Bảo vệ dữ liệu cá nhân. |
| **Đạo đức động vật thí nghiệm (*In vivo Animal Welfare / IACUC*)** | **Không phát sinh thử nghiệm *in vivo*** | Ba nghiên cứu trên nền mô động vật (`P02` thịt/da gà, `P33` phi-lê cá chép, `P35` tôm thẻ chân trắng) và hai nghiên cứu trứng vỏ (`P05`, `P10`) đều sử dụng nguyên liệu thực phẩm thương mại sau thu hoạch, không can thiệp trên động vật sống. |
| **An toàn sinh học nguồn dữ liệu (*Dual-Use Research of Concern — DURC*)** | **An toàn (Cấp độ BSL-1/BSL-2 thực phẩm phổ thông)** | Các tác nhân vi sinh được phân tích (*E. coli*, *S. aureus*, *Salmonella* Enteritidis/Typhimurium, *Aspergillus flavus*, hệ vi sinh hiếu khí tự nhiên APC) là vi sinh vật chỉ điểm vệ sinh thực phẩm thông thường. Tài liệu và mã nguồn chỉ phân tích hiệu quả khử nhiễm, không chứa quy trình nuôi cấy tăng độc lực hay phát tán mầm bệnh. |

### **1.2. Tuân thủ Bản quyền Khoa học Mở (Open Access Attribution) & Vệ sinh Bảo mật Mã nguồn (Secret Hygiene)**

1. **Tôn trọng Sở hữu Trí tuệ & Giấy phép Truy cập Mở (CC-BY / Open Access):**
   * Toàn bộ 22 bài báo định lượng được truy xuất hợp pháp từ nguồn Open Access qua danh mục mở **OpenAlex** (các nhà xuất bản Nature Portfolio *Scientific Reports*, MDPI *Foods / Water / Applied Sciences / Coatings*, Springer *Food and Bioprocess Technology / Plasma Chemistry and Plasma Processing*, Frontiers, và tạp chí chuyên ngành mở).
   * Dữ liệu số hóa/trích xuất bảng biểu thuộc phạm vi dữ kiện khoa học thực nghiệm (*factual experimental measurements*) và được ghi công nguồn gốc đầy đủ 100% tới mã bài `P01`–`P38`, tên tác giả, năm xuất bản và liên kết DOI xác thực trong [`docs/03_LITERATURE_REVIEW_TEMPLATE.md`](03_LITERATURE_REVIEW_TEMPLATE.md) và [`claims/CLAIM_REGISTER.md`](../claims/CLAIM_REGISTER.md). Không lưu trữ trái phép bản sao PDF có bản quyền thương mại lên kho GitHub công khai.
2. **Bảo mật Kho lưu trữ & Chống Rò rỉ Khóa Bí mật (Repository Secret & Credential Hygiene):**
   * Toàn bộ quy trình chạy trên môi trường ảo cục bộ `.venv` (Python 3.11) với các thư viện mã nguồn mở chuẩn (`pandas`, `numpy`, `scipy`, `statsmodels`, `matplotlib`, `seaborn`); **không nhúng bất kỳ API key, access token, mật khẩu hay đường dẫn thông tin nhạy cảm cá nhân nào** trong mã nguồn Python hoặc Jupyter Notebooks.
   * Tệp `.gitignore` chặn triệt để việc đẩy thư mục môi trường `.venv/`, bộ nhớ đệm `__pycache__/` và các tệp nháp cục bộ lên kho lưu trữ.

---

## **2. Công bằng Miền Dữ liệu & Kiểm toán Thiên kiến Phân nhóm (Domain Fairness & Subgroup Bias Audit)**

Mặc dù bộ dữ liệu không chứa các biến nhân khẩu học bệnh nhân (giới tính, chủng tộc, tuổi), nguyên lý **Công bằng & Kiểm toán Thiên kiến (Fairness & Bias)** trong Khoa học Dữ liệu Y sinh vẫn áp dụng trực tiếp và mang ý nghĩa sống còn dưới dạng **Thiên kiến Miền Sinh học – Thực phẩm (Domain & Taxonomic Subgroup Bias)**. Một mô hình thống kê bị lệch về nhóm mẫu "dễ khử khuẩn" trong phòng thí nghiệm sẽ tạo ra sự bảo vệ an toàn thực phẩm bất bình đẳng và nguy hiểm cho người tiêu dùng các nhóm thực phẩm phức tạp.

### **2.1. Ma trận Kiểm toán Bất bình đẳng Hiệu năng Theo Phân nhóm Nền mẫu & Vi sinh vật**

| Trục Phân nhóm Kiểm toán (Subgroup Axis) | Phân nhóm Đối chiếu trong Kho Dữ liệu ($N = 22$ / Nội bài) | Hiệu lực Thực nghiệm & Sai lệch Quan sát | Nguy cơ Thiên kiến nếu Không Phân tầng & Biện pháp Khắc phục của Dự án |
| :--- | :--- | :--- | :--- |
| **1. Bản chất Hóa sinh & Cấu trúc Bề mặt Nền Thực phẩm (`stratum` / `food_submatrix`)** | • Huyền phù lỏng không bị chặn ($n=7$): **$3.874 \pm 1.730\ \log_{10}$** (+2 bài LOD $\ge 4, > 6$)<br>• Vỏ trứng trơn *in-situ* ($n=2$): **$3.665 \pm 0.049\ \log_{10}$**<br>• Nông sản trơn gây nhiễm nhân tạo, $\text{pH} \le 2.8$ ($n=2$: `P28`, `P30`): **$3.13\text{–}3.46\ \log_{10}$**<br>• Nông sản thô vi sinh tự nhiên ($n=6$): **$-0.01\text{ đến }2.49\ \log_{10}$** ($0/6$ đạt $3\ \log_{10}$)<br>• Mô động vật giàu đạm/lipid ($n=3$: gà `P02`, cá `P33`, tôm `P35`): **thấp nhất** (riêng `P02` trung bình chỉ **$0.245 \pm 0.132\ \log_{10}$**, $0/3$ đạt $3\ \log_{10}$) | **Chênh lệch cực lớn ($> 3.0\ \log_{10}$)** giữa ống nghiệm/bề mặt trơn và mô thịt-cá hoặc nông sản tự nhiên có màng sinh học (*biofilm*). | **Thiên kiến đại diện đa số (*Majority-Regime Bias*):** Y văn PAW giai đoạn đầu tập trung dày đặc vào ống nghiệm. Nếu gộp trung bình thô toàn y văn ($\approx 2.78\ \log_{10}$) để khuyến nghị chung, nhóm thực phẩm giàu đạm động vật (thịt, thủy sản — nguồn lây *Salmonella* hàng đầu) chịu rủi ro khử trùng thất bại nặng nhất. **Khắc phục:** Mở rộng mục tiêu nhóm rắn từ $3 \rightarrow 11$ bài để cân bằng $11:11$, tách rõ hệ số phạt $\hat{\beta}_{\text{rắn}} = -1.998\ \log_{10}$ và báo cáo riêng biệt 3 tiểu phân nhóm thực phẩm rắn. |
| **2. Đặc tính Vách Tế bào Vi khuẩn, Giới Nấm & Ngưỡng Axit (`bacteria_species` / Taxonomic Bias)** | • Vi khuẩn Gram âm (*E. coli*) vs Gram dương (*S. aureus*) trên 18 khối mô gà `P02`: *E. coli* giảm **$0.280$** vs *S. aureus* **$0.209\ \log_{10}$** ($\Delta = +0.071 \pm 0.040$, đúng ở **18/18 cặp**, Wilcoxon $p = 0.00019$)<br>• Nghiên cứu huyền phù dùng PAW nhẹ (`P11` [8], $\text{pH} = 3.50$ thiết kế làm nền phối hợp PEF): chỉ giảm **$0.80\ \log_{10}$** (ca duy nhất Nhóm 1 dưới $3\ \log_{10}$), trong khi nấm mốc *Aspergillus flavus* (`P26` [14]) đạt **$3.22\ \log_{10}$** trong huyền phù axit mạnh nhưng chưa có bằng chứng tương đương trên hạt/thực phẩm rắn | Vi khuẩn Gram dương có lớp peptidoglycan dày ($20\text{–}80\text{ nm}$) kháng peroxid hóa mạnh hơn màng ngoài lipopolysaccharide của Gram âm; đồng thời hiệu lực huyền phù sụp đổ nhanh nếu pH không đủ axit (`P11` $\text{pH} = 3.50$). | **Thiên kiến vi sinh chỉ điểm (*Indicator-Pathogen Bias*):** Thẩm định máy PAW chỉ bằng *E. coli* sẽ đánh giá quá cao độ an toàn trước *S. aureus* (sinh độc tố ruột bền nhiệt), *Listeria monocytogenes* hoặc nấm mốc sinh Aflatoxin B1 trên nền rắn. **Khắc phục:** Ghi rõ giới hạn phạm vi loài trong Biểu mẫu 06 và khuyến nghị kiểm định đa chủng bắt buộc gồm cả Gram dương và nấm/bào tử. |
| **3. Thiên kiến Công bố & Thiên kiến Cắt cụt Trần Đếm Khuẩn lạc (*Publication & LOD Censoring Bias*)** | • Thiên kiến công bố: Các kết quả âm tính trên thực phẩm rắn (như $-0.01\ \log_{10}$ hay $+0.24\ \log_{10}$) ít được đăng trên tạp chí tổng quát nếu không ghép kèm công nghệ phụ (siêu âm, chitosan, phage).<br>• Thiên kiến cắt cụt LOD: 2 bài diệt sạch hoàn toàn (`P15` $\ge 4.0$, `P21` $> 6.0$) bị loại nếu dùng OLS thường. | Bỏ bài nhánh phụ khiến nhóm rắn bị thiếu mẫu; ngược lại, bỏ bài chạm trần LOD khiến OLS đánh giá thấp chênh lệch $0.278\ \log_{10}$ và mất $31\%$ lực thống kê. | **Khắc phục Kép:** (1) Trích xuất nhánh đối chứng **PAW đơn thuần** từ cả các bài nghiên cứu công nghệ phối hợp (`P02` PAW+US, `P11` PAW+PEF, `P27` PAW+US, `P30` PAW+phage, `P33` PAW+chitosan) để thu hồi trung thực các kết quả hiệu lực thấp của PAW đơn lẻ, chống thiên kiến xuất bản kết quả dương! (2) Dùng **Gaussian Tobit MLE** và **Log-Rank** bảo toàn 100% các ca chạm trần LOD. |
| **4. Đa dạng Địa lý, Điều kiện Kinh tế & Thiết bị Phóng điện (*Geographic & Equipment Equity*)** | 22 nghiên cứu trải rộng trên **14+ quốc gia thuộc Châu Á, Châu Âu và Mỹ Latinh**: Trung Quốc (`P01`, `P04`, `P24`, `P26`, `P33`, `P38`), Đài Loan (`P05`, `P10`), Thái Lan (`P02`, `P35`), Hàn Quốc (`P14`, `P27`, `P29`), Nepal (`P37`), Thổ Nhĩ Kỳ (`P28`, `P30`), Brazil (`P15`), Na Uy/Anh (`P06`, `P21`), Ireland (`P20`), Ý (`P08`), Slovakia (`P11`). | Bao phủ từ thiết bị **hồ quang trượt xoay chiều chi phí thấp** tự chế tại phòng thí nghiệm đại học đang phát triển (Nepal `P37`, Thái Lan `P35`), **DBD đồng trục dùng không khí thường** (Brazil `P15`) đến **hệ thống quy mô pilot công nghiệp** (Hàn Quốc `P29`) và plasma vi sóng (`P14`). | Đảm bảo kết luận khoa học không bị độc quyền hay thiên lệch bởi các buồng plasma khí hiếm đắt tiền ở các nước phát triển, phù hợp để định hướng chuyển giao công nghệ bảo quản nông sản – thủy sản bền vững tại Việt Nam và các quốc gia đang phát triển. |

---

## **3. An toàn Triển khai, Giám sát Con người trong Vòng lặp & An toàn Lao động (Deployment Safety & Human-in-the-Loop Governance)**

### **3.1. Định vị Vai trò Hệ thống: Công cụ Hỗ trợ Quyết định Kỹ thuật – Vi sinh (Decision-Support Only)**

> [!IMPORTANT]
> **Tuyên bố Giới hạn Trách nhiệm Triển khai (Non-Autonomous Microbiological Release Policy):**  
> Các phương trình hồi quy Tobit MLE, ngưỡng phân loại $\ge 3.0\ \log_{10}$ và quy luật tương tác đầu phun $\times$ thể tích trong dự án này được định vị nghiêm ngặt là **Công cụ Hỗ trợ Ra quyết định Thiết kế Quy trình Khử nhiễm (Decontamination Engineering Decision-Support System — tương đương CDSS trong y khoa)**. Mô hình **TUYỆT ĐỐI KHÔNG** được sử dụng để tự động chứng nhận đạt chuẩn vi sinh hay thay thế xét nghiệm nuôi cấy đếm khuẩn lạc thực tế (**ISO 4833 / ISO 6579 / FDA BAM CFU plating**) trước khi xuất xưởng lô thực phẩm thương mại hoặc vật tư y sinh.

### **3.2. Quy trình Giám sát của Chuyên gia Con người theo Chuẩn HACCP (Human-in-the-Loop — HITL)**

Khi chuyển giao kết quả thống kê sang thiết kế bồn rửa thực phẩm hoặc khử khuẩn bề mặt sinh học, bắt buộc duy trì **3 lớp giám sát của con người (Human-in-the-Loop)** gắn với hệ thống Phân tích Mối nguy và Điểm Kiểm soát Tới hạn (**HACCP**):

```mermaid
flowchart LR
    A["Mô hình Thống kê PAW (Tobit MLE & P10/P02 OLS)<br/>Dự báo cửa sổ thông số & cảnh báo phạt nền rắn -2.0 log10"] --> B["Lớp HITL 1: Kỹ sư Công nghệ & Cảm biến Lý hóa Inline<br/>Giám sát pH, ORP, H2O2 & mật độ đầu phun/thể tích thực"]
    B --> C["Lớp HITL 2: Chuyên gia Vi sinh An toàn Thực phẩm (QA/QC)<br/>Nuôi cấy đĩa thạch CFU xác nhận trên nền mẫu thực tế (Challenge Test)"]
    C --> D["Lớp HITL 3: Quản lý HACCP & Thẩm định Cảm quan/Hóa dư<br/>Kiểm soát Nitrite tồn dư, oxy hóa lipid & thông khí O3/NOx nhà xưởng"]
```

1. **Lớp HITL 1 — Giám sát Cảm biến Lý hóa Thời gian thực thay vì Hẹn giờ Mở (*Closed-Loop Sensor Verification*):** Phân tích nội bài `P05` chứng minh ORP và hiệu lực diệt khuẩn của PAW suy giảm song hành rất nhanh sau 24 giờ bảo quản ($r = 0.720, p = 0.044$), và `P10` chứng minh việc tăng thể tích bồn rửa lên $1000\text{ mL}$ với 1 đầu phun làm sụp đổ hiệu lực xuống $0.037\ \log_{10}$ ($p = 1.43 \times 10^{-5}$). Do đó, kỹ sư vận hành không được phép cài đặt máy rửa theo thời gian cố định mù quáng; bắt buộc phải có cảm biến `pH`, `ORP` và que thử/quang phổ `H2O2` kiểm tra từng mẻ, với ngưỡng ngắt cảnh báo khi $\text{pH} > 3.5$ hoặc $\text{ORP}$ tụt dưới ngưỡng thiết kế.
2. **Lớp HITL 2 — Thẩm định Thử thách Vi sinh Thực nghiệm (*Mandatory Wet-Lab Challenge Testing*):** Trước khi áp dụng cho bất kỳ loại thực phẩm mới nào (đặc biệt là thịt gia cầm, phi-lê cá, tôm, rau mầm), cán bộ vi sinh QA/QC bắt buộc thực hiện thử nghiệm cấy chủng chỉ điểm và nuôi cấy đếm khuẩn lạc độc lập để xác nhận mức giảm $\log_{10}\text{ CFU/g}$ thực tế và kết hợp công nghệ rào cản đa tầng (*hurdle technology*: phóng điện *in-situ* đa đầu phun, sóng siêu âm nhẹ, bảo quản dây chuyền lạnh).
3. **Lớp HITL 3 — Kiểm soát An toàn Hóa dư Thực phẩm, Chất lượng Cảm quan & An toàn Lao động Nhà xưởng:**
   * **An toàn hóa dư & chất lượng thực phẩm:** PAW rất axit ($\text{pH} \le 2.5$) chứa nồng độ $\text{NO}_2^-$ và $\text{H}_2\text{O}_2$ cao có thể để lại dư lượng **nitrite** trên rau ăn lá/thịt (cần kiểm soát dưới giới hạn tối đa cho phép theo QCVN / Codex Alimentarius để ngừa hình thành nitrosamine) và thúc đẩy quá trình peroxid hóa lipid gây biến màu hoặc mùi ôi trên phi-lê cá/thịt giàu chất béo nếu ngâm quá lâu.
   * **An toàn điện cao áp & khí thải nghề nghiệp (*Occupational Health & Safety*):** Hệ thống phát plasma lạnh khí quyển sử dụng nguồn cao áp (kV) trong môi trường ẩm ướt và phát sinh khí **Ozone ($\text{O}_3$)** cùng **Oxit Nitơ ($\text{NO}_x$)** độc hại cho đường hô hấp. Mọi buồng rửa *in-situ* triển khai thực tế bắt buộc phải có lồng chắn cách điện liên động (*interlock*), hệ thống hút khí thải qua bộ xúc tác phân hủy ozone và cảm biến cảnh báo nồng độ $\text{O}_3$ không khí dưới giới hạn phơi nhiễm nghề nghiệp (OSHA/NIOSH PEL $\le 0.1\text{ ppm}$).
