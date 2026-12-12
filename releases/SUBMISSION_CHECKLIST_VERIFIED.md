# DANH MỤC KIỂM TRA TRƯỚC KHI NỘP BÀI ĐÃ XÁC MINH (FINAL SUBMISSION CHECKLIST — v1.0.0)

**Cơ sở đối chiếu:** Mục 6 — *Sổ tay Hướng dẫn Dự án Học phần* (`docs/00_SO_TAY_HUONG_DAN_DU_AN.md`)  
**Dự án:** Phân tích thứ cấp & Hồi quy kiểm duyệt hiệu quả khử khuẩn của nước hoạt hóa plasma (PAW) ($N = 22$ nghiên cứu độc lập)  
**Nhóm thực hiện:** Phạm Trường Giang (`202414495`) & Nguyễn Tiến Lộc (`202414537`) | **GVHD:** TS. Trần Anh Vũ (HUST 2026)

---

## Bảng Đối chiếu 10/10 Hạng mục Bắt buộc

| STT | Hạng mục Kiểm tra (Mục 6 Sổ tay) | Trạng thái | Bằng chứng Xác minh Cụ thể trong Kho lưu trữ |
| :-: | :--- | :-: | :--- |
| **1** | **Kho lưu trữ đủ 7 thư mục chuẩn** (`docs`, `data`, `notebooks`, `prompts`, `claims`, `reports`, `releases`) | ✅ **Đạt** | Toàn bộ 7 thư mục chuẩn + `scripts/` + `.gitignore` + `requirements.txt` đã được tổ chức sạch sẽ, không còn tệp rác tạm (`test.xlsx`, `test_link.xlsx`). |
| **2** | **Tệp `README.md` đủ 5 mục bắt buộc** & hướng dẫn cài đặt chạy thử thành công trên máy sạch | ✅ **Đạt** | [`../README.md`](../README.md) đầy đủ 5 mục: (1) Mục tiêu dự án, (2) Mô tả dữ liệu & OA Licensing, (3) Sơ đồ Mermaid & kiến trúc 7 thư mục, (4) Hướng dẫn `.venv` Python 3.11 & lệnh `nbconvert --execute`, (5) 4 Giới hạn nghiên cứu. |
| **3** | **Toàn bộ 8 biểu mẫu (`01` đến `08`) trong `docs/`** được điền đầy đủ nội dung (không để trống mục nào) | ✅ **Đạt** | Đầy đủ `docs/01_CLINICAL_QUESTION_TEMPLATE.md` đến `docs/08_PROJECT_REFLECTION_TEMPLATE.md`, không còn đoạn mẫu trống hay placeholder `[Điền...]`. |
| **4** | **Từ điển dữ liệu (Data Dictionary)** khớp chính xác 100% tên cột trong tệp dữ liệu và notebook | ✅ **Đạt** | [`../data/DATA_DICTIONARY.md`](../data/DATA_DICTIONARY.md) và [`../data/data_dictionary.csv`](../data/data_dictionary.csv) đồng bộ 100% (160 mục trên 11 tệp CSV thực tế + từ điển) với `docs/02`, `docs/04`, `docs/05` và 3 notebook `01`–`03`. |
| **5** | **Mọi trích dẫn tài liệu tham khảo trong `03_LITERATURE_REVIEW_TEMPLATE.md`** đã được kiểm chứng tồn tại thực tế | ✅ **Đạt** | 100% DOI của 22 nghiên cứu định lượng (`[1]`–`[22]` / `P01`–`P38`, bao gồm kiểm chứng chéo `P04` arXiv vs *Water Research*) và 11 tài liệu bổ trợ nông học/tổng quan đã được xác minh thủ công. |
| **6** | **Mọi kiểm định thống kê** đều kiểm tra giả định và báo cáo kèm khoảng tin cậy / cỡ ảnh hưởng | ✅ **Đạt** | Đầy đủ Shapiro–Wilk, Levene, Breusch–Pagan, VIF, tần số kỳ vọng tối thiểu ($E_{\min} = 5,00$), 95% CI, Cohen's $d$, rank-biserial $r$, Cramér's $V$, partial $\eta^2$, tính toán Power và 6 kịch bản độ nhạy + LOSO 16/14 vòng trong `notebooks/03_inference_and_tobit.ipynb` và `docs/05`–`06`. |
| **7** | **Tệp `docs/AI_USAGE_DECLARATION.md`** hoàn thiện và **toàn bộ lịch sử prompt** lưu trong `prompts/` | ✅ **Đạt** | [`../docs/AI_USAGE_DECLARATION.md`](../docs/AI_USAGE_DECLARATION.md) (5 lớp kiểm chứng + 5 lỗi AI đã sửa `ERR-AI-01`..`ERR-AI-05`) + [`../prompts/README.md`](../prompts/README.md) & 3 tệp nhật ký `01`–`03` (`PRM-01`..`PRM-10`). |
| **8** | **Sổ đăng ký tuyên bố trong `claims/`** liên kết từng kết luận với bằng chứng cụ thể | ✅ **Đạt** | [`../claims/CLAIM_REGISTER.md`](../claims/CLAIM_REGISTER.md) và [`../claims/claim_register.csv`](../claims/claim_register.csv) đăng ký 18 tuyên bố (`C01`–`C18`) gắn đầy đủ Notebook, CSV, Bảng/Hình, trích dẫn `[1]`–`[22]` và chỉ số tin cậy. |
| **9** | **Dữ liệu y tế ẩn danh hoàn toàn**, không rò rỉ thông tin nhạy cảm (PII/PHI) hoặc API keys trong mã nguồn | ✅ **Đạt** | 100% dữ liệu thực nghiệm vi sinh Open Access (Zero PII/PHI); `.gitignore` chặn `.env`, `*.key`, `*.pem`; kiểm tra toàn bộ mã nguồn và prompt xác nhận 0 khóa bí mật bị rò rỉ. |
| **10** | **Gói phát hành chính thức `v1.0.0`** được chuẩn bị đầy đủ trong thư mục `releases/` | ✅ **Đạt** | [`v1.0.0_RELEASE_NOTES.md`](v1.0.0_RELEASE_NOTES.md) và bản kiểm toán này sẵn sàng tạo tag GitHub Release `v1.0.0`; các sản phẩm cuối kỳ tại `reports/` (DOCX đã điền tên nhóm/GVHD, MD + 5 hình 300 DPI, Slide HUST 15 trang, Case Study giáo dục) đã đóng băng hoàn chỉnh. |
