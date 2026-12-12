# **SỔ TAY HƯỚNG DẪN DỰ ÁN HỌC PHẦN**

**Môn học:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (Biomedical Statistics and Data Science Foundations)

# **1\. Giới thiệu & Mục tiêu học tập (Introduction & Learning Outcomes)**

Tài liệu này quy định "hệ điều hành dự án" (project operating system) chuẩn mực cho toàn bộ quá trình nghiên cứu và phân tích dữ liệu y sinh của sinh viên. Thay vì chỉ nộp một file báo cáo hoặc mã nguồn rời rạc, sinh viên phải thực hiện dự án theo quy trình khoa học mở, có thể kiểm chứng và tái lập.

Sau khi hoàn thành dự án, sinh viên đạt được các năng lực cốt lõi:

* **Xây dựng câu hỏi lâm sàng:** Chuyển hóa vấn đề y tế thành giả thuyết thống kê có thể kiểm định.  
* **Kiểm toán dữ liệu:** Đánh giá tính toàn vẹn, nguồn gốc, chất lượng và mức độ tuân thủ chuẩn FAIR của dữ liệu y sinh.  
* **Tổng quan y văn có kiểm chứng:** Kết hợp công cụ AI và cơ sở dữ liệu hàn lâm để tổng hợp bằng chứng chính xác.  
* **Phân tích thống kê & Đánh giá mô hình:** Thiết kế kế hoạch phân tích (SAP), thực thi kiểm định và đánh giá rủi ro/hiệu chuẩn mô hình.  
* **Minh bạch hóa AI & Đạo đức:** Ghi chép đầy đủ lịch sử sử dụng AI, đảm bảo quyền riêng tư và công bằng y tế.  
* **Tạo lập sản phẩm tái lập:** Quản lý mã nguồn, siêu dữ liệu và phát hành bản đóng gói hoàn chỉnh trên GitHub.

# **2\. Kiến trúc Kho lưu trữ & Quy trình GitHub (Repository Architecture & GitHub Workflow)**

## **2.1. Cấu trúc thư mục chuẩn của Repository**

Mỗi nhóm sinh viên phải khởi tạo một kho lưu trữ (Repository) trên GitHub tuân thủ nghiêm ngặt cấu trúc 7 thư mục sau:

* `docs/`: Chứa các tài liệu thiết kế từ 01 đến 08 và AI\_USAGE\_DECLARATION.md  
* `data/`: Dữ liệu thô (hoặc script tải dữ liệu), dữ liệu đã làm sạch, Data Dictionary  
* `notebooks/`: Các file Jupyter Notebook / R Markdown đánh số theo thứ tự thực thi  
* `prompts/`: Lưu trữ toàn bộ lịch sử prompt (Prompt Logs) đã dùng với AI  
* `claims/`: Sổ đăng ký tuyên bố khoa học (Claim Register) gắn với bằng chứng  
* `reports/`: Báo cáo tổng kết cuối kỳ, slide thuyết trình và nghiên cứu tình huống (Case Study)  
* `releases/`: Các gói phát hành chính thức (v1.0, v2.0) kèm mã nguồn đóng băng  
* `README.md`: Tệp hướng dẫn tổng quan của dự án

## **2.2. Tiêu chuẩn tệp README.md**

Tệp README.md ở thư mục gốc bắt buộc phải có đầy đủ 5 phần:

1. **Mục tiêu dự án (Objectives):** Tóm tắt bài toán y sinh và câu hỏi nghiên cứu chính.  
2. **Mô tả dữ liệu (Dataset Description):** Nguồn gốc, kích thước mẫu, các biến chính và điều khoản bản quyền/cấp phép (licensing).  
3. **Quy trình làm việc (Workflow):** Sơ đồ hoặc các bước xử lý từ dữ liệu thô đến kết quả cuối cùng.  
4. **Hướng dẫn cài đặt & Thực thi (Setup Instructions):** Phiên bản ngôn ngữ (Python/R), danh sách thư viện (requirements.txt / environment.yml) và câu lệnh chạy từng bước.  
5. **Giới hạn của nghiên cứu (Limitations):** Các ràng buộc về cỡ mẫu, thiên kiến dữ liệu hoặc phạm vi áp dụng lâm sàng.

## **2.3. Quy trình làm việc trên GitHub (GitHub Workflow)**

* **Issues:** Mọi đầu việc (làm sạch dữ liệu, chạy kiểm định, viết báo cáo) phải được tạo thành Issue và gán cho thành viên phụ trách.  
* **Project Boards & Milestones:** Sử dụng bảng Kanban (To Do / In Progress / Review / Done) và chia dự án theo các cột mốc (Milestones) tương ứng với từng giai đoạn nộp biểu mẫu.  
* **Pull Requests (PR):** Không push trực tiếp lên nhánh main. Mọi thay đổi phải thông qua PR và được ít nhất 1 thành viên khác review.  
* **Releases:** Đóng gói phiên bản hoàn chỉnh tại các mốc nộp giữa kỳ và cuối kỳ bằng tính năng GitHub Releases.

# **3\. Hướng dẫn Chi tiết Từng Giai đoạn Thực hiện (Workflow & Templates)**

Sinh viên thực hiện dự án tuần tự qua **8 biểu mẫu cốt lõi** (lưu trong thư mục `docs/`) cùng các quy chuẩn kiểm soát chất lượng đi kèm.

## **Bước 1: Xây dựng Câu hỏi Lâm sàng (`docs/01_CLINICAL_QUESTION_TEMPLATE.md`)**

* **Bối cảnh (Background):** Mô tả thực trạng y tế/kỹ thuật y sinh đang gặp phải và khoảng trống tri thức cần giải quyết.  
* **Các bên liên quan (Stakeholders):** Xác định rõ ai là người hưởng lợi hoặc chịu tác động từ kết quả (bác sĩ lâm sàng, bệnh nhân, kỹ sư vận hành thiết bị, nhà quản lý bệnh viện).  
* **Khung cấu trúc câu hỏi (PICO/PECO):**  
  * Biến phơi nhiễm / Can thiệp (Exposures / Interventions): Yếu tố tác động hoặc đặc trưng tín hiệu/hình ảnh đầu vào.  
  * Biến kết cục (Outcomes): Chỉ số lâm sàng hoặc trạng thái bệnh lý cần đo lường.  
* **Giả thuyết nghiên cứu (Hypothesis):** Phát biểu rõ ràng Giả thuyết không (H0) và Giả thuyết đối (Ha).  
* **Tác động kỳ vọng (Expected Impact):** Kết quả nghiên cứu sẽ cải thiện quy trình chẩn đoán, điều trị hoặc hiệu năng thiết bị như thế nào.

## **Bước 2: Kiểm toán Dữ liệu (`docs/02_DATA_AUDIT_TEMPLATE.md`)**

Trước khi chạy bất kỳ mô hình nào, sinh viên phải thực hiện kiểm toán toàn diện bộ dữ liệu:

* **Danh mục dữ liệu (Dataset Inventory):** Liệt kê tên tệp, định dạng, dung lượng, số lượng bản ghi (N) và số lượng biến (p).  
* **Nguồn gốc & Cấp phép (Provenance & Licensing):** Ghi rõ dữ liệu thu thập từ đâu (PhysioNet, MIMIC, bệnh viện đối tác, hay đo đạc tại Lab), giấy phép sử dụng (CC-BY, DUA) và tình trạng ẩn danh hóa.  
* **Đánh giá tuân thủ chuẩn FAIR:** Kiểm tra mức độ Findable (Có định danh/DOI rõ ràng), Accessible (Giao thức truy cập chuẩn), Interoperable (Định dạng mở như CSV, DICOM, EDF), và Reusable (Có siêu dữ liệu đi kèm).  
* **Đánh giá chất lượng & Dữ liệu khuyết (Quality & Missingness):** Thống kê tỷ lệ giá trị khuyết (NA/NaN) theo từng biến, xác định cơ chế khuyết (MCAR, MAR, MNAR), phát hiện giá trị ngoại lai (outliers) hoặc lỗi nhiễu thiết bị.

## **Bước 3: Tổng quan Y văn (`docs/03_LITERATURE_REVIEW_TEMPLATE.md`)**

* **Chiến lược tìm kiếm (Search Strategy):** Ghi lại từ khóa tìm kiếm, toán tử Boolean (AND, OR) và các cơ sở dữ liệu đã truy xuất (PubMed, IEEE Xplore, Google Scholar, Semantic Scholar).  
* **Sử dụng AI có kiểm soát (AI Review):** Có thể dùng công cụ AI (Elicit, Consensus, NotebookLM, Gemini) để tóm tắt bài báo, **nhưng bắt buộc phải xác minh thủ công 100% trích dẫn** (tên tác giả, năm, DOI, số liệu gốc) để loại bỏ ảo giác AI (hallucination).  
* **Ma trận bằng chứng (Evidence Matrix):** Lập bảng tổng hợp các nghiên cứu liên quan gồm các cột: Tác giả/Năm \| Thiết kế nghiên cứu \| Cỡ mẫu \| Phương pháp thống kê/Mô hình \| Kết quả chính \| Hạn chế.  
  \|---\|---\|---\|---\|

## **Bước 4: Kế hoạch Đảm bảo Tính Tái lập (`docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md`)**

* **Quản lý kho lưu trữ & Phiên bản:** Quy ước đặt tên nhánh, quy tắc commit và quản lý môi trường ảo (conda, venv, Docker).  
* **Siêu dữ liệu & Từ điển dữ liệu (Metadata & Data Dictionary):** Lập bảng giải thích chi tiết từng biến: Tên biến \| Mô tả ý nghĩa y sinh \| Kiểu dữ liệu (Nominal/Ordinal/Continuous) \| Đơn vị đo lường \| Khoảng giá trị hợp lệ.  
* **Hướng dẫn thực thi (Execution Pipeline):** Đảm bảo người khác có thể chạy lại toàn bộ phân tích từ đầu đến cuối bằng một câu lệnh hoặc tuần tự các notebook (`01_cleaning.ipynb` \-\> `02_eda.ipynb` \-\> `03_inference.ipynb`) với hạt giống ngẫu nhiên cố định (`random_seed = 42`).

## **Bước 5: Kế hoạch Phân tích Thống kê (`docs/05_STATISTICAL_ANALYSIS_PLAN.md`)**

Tài liệu này phải được hoàn thiện **trước khi** thực hiện các kiểm định chính thức để tránh hiện tượng p-hacking:

* **Định nghĩa biến số:** Phân định rõ biến độc lập (predictors), biến phụ thuộc (outcomes) và biến gây nhiễu (confounders).  
* **Lựa chọn phương pháp & Giả định (Methods & Assumptions):** Nêu rõ phương pháp thống kê dự kiến (ví dụ: Independent t-test, ANOVA, Logistic Regression, Kaplan-Meier) cùng các giả định đi kèm (phân phối chuẩn, phương sai đồng nhất, tính độc lập).  
* **Tính toán Cỡ mẫu & Lực kiểm định (Sample Size & Power):** Trình bày mức ý nghĩa alpha (thường là 0.05), lực kiểm định 1 \- beta (thường lớn hơn hoặc bằng 0.80) và cỡ ảnh hưởng kỳ vọng (Effect Size).  
* **Phân tích thay thế (Alternative / Sensitivity Analyses):** Phương án dự phòng khi dữ liệu vi phạm giả định (ví dụ: chuyển sang Mann-Whitney U hoặc Kruskal-Wallis nếu dữ liệu lệch nặng; biến đổi logarit).

## **Bước 6: Đánh giá Mô hình (`docs/06_MODEL_EVALUATION_TEMPLATE.md`)**

Áp dụng cho cả mô hình thống kê cổ điển và mô hình học máy y sinh:

* **Chỉ số hiệu năng (Metrics):** Lựa chọn thước đo phù hợp với bài toán y tế (ví dụ: Sensitivity, Specificity, PPV, NPV, AUROC, AUPRC, F1-score cho phân loại; RMSE, MAE, R-squared cho hồi quy).  
* **Đánh giá độ bất định & Hiệu chuẩn (Uncertainty & Calibration):** Báo cáo khoảng tin cậy 95% (95% CI) cho mọi chỉ số (dùng Bootstrapping nếu cần) và kiểm tra đường cong hiệu chuẩn (Calibration curve) xem xác suất dự đoán có khớp với tỷ lệ bệnh thực tế hay không.  
* **Đánh giá rủi ro & Giới hạn (Risk Assessment & Limitations):** Phân tích hậu quả lâm sàng của Âm tính giả (False Negative \- bỏ sót bệnh) và Dương tính giả (False Positive \- chẩn đoán nhầm).

## **Bước 7: Đánh giá Đạo đức Nghiên cứu (`docs/07_ETHICAL_REVIEW_TEMPLATE.md`)**

* **Quyền riêng tư & Bảo mật (Privacy):** Đảm bảo tuân thủ nguyên tắc ẩn danh dữ liệu y tế (loại bỏ thông tin định danh cá nhân PII/PHI theo chuẩn HIPAA/GDPR).  
* **Công bằng & Thiên kiến (Fairness & Bias):** Kiểm tra hiệu năng mô hình trên các phân nhóm nhạy cảm (giới tính, độ tuổi, vùng miền, sắc tố da) để đảm bảo mô hình không phân biệt đối xử hoặc hoạt động kém trên nhóm thiểu số.  
* **An toàn triển khai (Safety & Deployment Risks):** Xác định rõ vai trò của hệ thống là công cụ hỗ trợ ra quyết định lâm sàng (CDSS), cần có sự giám sát của bác sĩ (Human-in-the-loop), không tự động thay thế chẩn đoán y khoa.

## **Bước 8: Tổng kết & Bài học Kinh nghiệm (`docs/08_PROJECT_REFLECTION_TEMPLATE.md`)**

* **Bài học kinh nghiệm (Lessons Learned):** Nhìn lại những thách thức kỹ thuật đã vượt qua (xử lý nhiễu dữ liệu thực tế, chọn sai kiểm định ban đầu, tối ưu hóa quy trình làm việc nhóm).  
* **Hướng phát triển tiếp theo:** Đề xuất cải tiến về thu thập thêm dữ liệu, thử nghiệm mô hình mới hoặc chuyển giao thành bài toán thực tế.

# **4\. Các Tiêu chuẩn Bắt buộc Về Tính Trung thực Khoa học**

## **4.1. Khai báo Sử dụng AI (`docs/AI_USAGE_DECLARATION.md`) & Lưu trữ Prompt (`prompts/`)**

Sinh viên được khuyến khích sử dụng AI như một trợ lý nghiên cứu nhưng phải tuân thủ 2 quy tắc:

1. **Tuyên bố sử dụng AI (`AI_USAGE_DECLARATION.md`):** Liệt kê đầy đủ công cụ đã dùng (ChatGPT, Claude, Gemini, GitHub Copilot...), mục đích sử dụng (gợi ý code, kiểm tra ngữ pháp, tìm ý tưởng), phương pháp con người kiểm chứng lại đầu ra (Human Verification) và những hạn chế/sai sót của AI mà nhóm đã phát hiện.  
2. **Tiêu chuẩn lưu trữ Prompt (`prompts/`):** Lưu lại toàn bộ lịch sử hội thoại/prompt quan trọng kèm lời giải thích lý do sử dụng (justification) vào thư mục `prompts/`.

## **4.2. Sổ đăng ký Tuyên bố Khoa học (`claims/`)**

Mọi kết luận quan trọng đưa ra trong báo cáo đều phải được ghi vào **Claim Register** (trong thư mục `claims/`) theo nguyên tắc: **Không có tuyên bố nào đứng một mình**. Mỗi tuyên bố (Claim) phải được liên kết trực tiếp tới:

* Bằng chứng cụ thể (Evidence: tên file notebook, bảng số liệu, biểu đồ, hoặc trích dẫn bài báo).  
* Mức độ tin cậy (Confidence: giá trị p-value, khoảng tin cậy 95% CI, hoặc mức độ bằng chứng).

## **4.3. Chuyển đổi thành Nghiên cứu Tình huống Giáo dục (Case Study Conversion)**

Các dự án xuất sắc sẽ được biên tập lại thành **Case Study** hoàn chỉnh (lưu trong `reports/`) gồm: Bối cảnh bài toán \-\> Bộ dữ liệu mẫu ẩn danh \-\> Câu hỏi thảo luận \-\> Hướng dẫn giải bằng mã nguồn để làm tài liệu học tập cho các khóa sinh viên tiếp theo.

# **5\. Tiêu chí Đánh giá (Grading Rubric)**

| Tiêu chí đánh giá | Trọng số | Xuất sắc (9.0 \- 10\) | Đạt yêu cầu (6.5 \- 8.5) | Chưa đạt (\< 5.0) |
| :---- | :---- | :---- | :---- | :---- |
| **1\. Câu hỏi lâm sàng & Kiểm toán dữ liệu** | 15% | Câu hỏi sắc bén, giả thuyết rõ; kiểm toán FAIR & missingness toàn diện, sâu sắc. | Có câu hỏi và giả thuyết; kiểm toán dữ liệu cơ bản đầy đủ. | Câu hỏi mơ hồ; bỏ qua bước kiểm tra chất lượng/dữ liệu khuyết. |
| **2\. Kế hoạch & Phân tích Thống kê (SAP)** | 25% | Chọn đúng kiểm định, kiểm tra đầy đủ giả định, có tính toán Power và phân tích thay thế. | Chọn đúng kiểm định chính nhưng thiếu kiểm tra giả định hoặc phân tích độ nhạy. | Áp dụng sai phương pháp thống kê cho loại dữ liệu/thiết kế nghiên cứu. |
| **3\. Đánh giá Mô hình & Diễn giải Lâm sàng** | 20% | Đánh giá đa chiều (hiệu năng, hiệu chuẩn, 95% CI); diễn giải sát thực tế y sinh. | Tính đúng các chỉ số hiệu năng cơ bản nhưng diễn giải còn mang tính toán học thuần túy. | Chỉ báo cáo con số thô, không đánh giá rủi ro/sai số lâm sàng. |
| **4\. Tính Tái lập & Kiến trúc GitHub** | 20% | Cấu trúc chuẩn 7 thư mục; chạy lại 100% kết quả mượt mà từ README; dùng PR/Issues chuẩn. | Đủ thư mục cơ bản; mã nguồn chạy được nhưng thiếu tài liệu/metadata chi tiết. | Mã nguồn lộn xộn, không thể chạy lại, thiếu README hoặc Data Dictionary. |
| **5\. Đạo đức, Claim Register & Minh bạch AI** | 20% | Đánh giá đạo đức sâu sắc; 100% tuyên bố có bằng chứng; khai báo AI & log prompt đầy đủ. | Có đánh giá đạo đức và khai báo AI nhưng liên kết bằng chứng chưa chặt chẽ. | Gian lận học thuật, dùng AI tạo trích dẫn giả hoặc không khai báo sử dụng AI. |

# **6\. Danh mục Kiểm tra Trước khi Nộp bài (Final Submission Checklist)**

Trước khi đóng gói bản `Release` cuối cùng trên GitHub, nhóm trưởng cần rà soát toàn bộ 10 hạng mục sau:

* Kho lưu trữ GitHub đã công khai (hoặc cấp quyền cho giảng viên) với đầy đủ 7 thư mục chuẩn (`docs`, `data`, `notebooks`, `prompts`, `claims`, `reports`, `releases`).  
* Tệp `README.md` đã hoàn thiện đủ 5 mục và hướng dẫn cài đặt chạy thử thành công trên máy sạch.  
* Toàn bộ 8 biểu mẫu từ `01_CLINICAL_QUESTION_TEMPLATE.md` đến `08_PROJECT_REFLECTION_TEMPLATE.md` trong thư mục `docs/` đã được điền đầy đủ nội dung (không để trống mục nào).  
* Từ điển dữ liệu (Data Dictionary) khớp chính xác 100% với tên cột trong các tệp dữ liệu và notebook.  
* Mọi trích dẫn tài liệu tham khảo trong `03_LITERATURE_REVIEW_TEMPLATE.md` đều đã được kiểm chứng tồn tại thực tế.  
* Mọi kiểm định thống kê đều đã kiểm tra giả định và báo cáo kèm khoảng tin cậy / cỡ ảnh hưởng.  
* Tệp `docs/AI_USAGE_DECLARATION.md` đã hoàn thiện và toàn bộ lịch sử prompt đã được lưu trong thư mục `prompts/`.  
* Sổ đăng ký tuyên bố trong thư mục `claims/` đã liên kết từng kết luận với bằng chứng cụ thể.  
* Dữ liệu y tế đã được ẩn danh hoàn toàn, không rò rỉ thông tin nhạy cảm hoặc API keys trong mã nguồn.  
* Đã tạo bản phát hành chính thức (`v1.0.0`) trong mục **Releases** trên GitHub.

