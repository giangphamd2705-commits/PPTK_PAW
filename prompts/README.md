# HỒ SƠ LƯU TRỮ LỊCH SỬ PROMPT AI (AI PROMPT LOGS)

**Dự án:** Đánh giá định lượng hiệu quả khử khuẩn của nước hoạt hóa plasma (PAW) trên thực phẩm rắn so với môi trường lỏng ($N = 22$ nghiên cứu độc lập; 120 điều kiện PAW đơn thuần)  
**Nhóm thực hiện:** Phạm Trường Giang (`202414495`) & Nguyễn Tiến Lộc (`202414537`)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ — Đại học Bách khoa Hà Nội (2026)

---

## 1. Mục đích và Quy chuẩn Lưu trữ

Thư mục này lưu trữ toàn bộ lịch sử các prompt trọng tâm đã sử dụng với trợ lý AI trong suốt vòng đời dự án theo đúng quy định tại **Mục 4.1 — Sổ tay Hướng dẫn Dự án Học phần**. Mỗi bản ghi prompt bao gồm đủ 5 thành phần kiểm toán:

1. **Mã định danh & Giai đoạn (`Prompt ID & Stage`):** Liên kết trực tiếp với quy trình nghiên cứu (Tổng quan y văn $\rightarrow$ Kiểm toán & Hồi quy Tobit $\rightarrow$ Trực quan hóa & Báo cáo).
2. **Lý do sử dụng (`Justification`):** Giải thích rõ vì sao nhóm cần sự hỗ trợ kỹ thuật của AI ở bước đó.
3. **Nội dung Prompt (`Prompt Text`):** Câu lệnh gốc và các ràng buộc phương pháp luận do nhóm đặt ra cho AI.
4. **Tóm tắt đầu ra của AI (`AI Output Summary`):** Khung mã nguồn, truy vấn hoặc cấu trúc bảng do AI đề xuất.
5. **Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification & Corrections`):** Các bước kiểm tra độc lập bằng PDF gốc / Python `.venv` và những lỗi của AI đã được nhóm phát hiện, bác bỏ hoặc sửa chữa.

---

## 2. Cấu trúc Danh mục Prompt Logs

| Tệp lưu trữ | Giai đoạn dự án | Các Prompt tiêu biểu | Trọng tâm kiểm chứng của con người |
| :--- | :--- | :--- | :--- |
| [`01_literature_screening_prompts.md`](01_literature_screening_prompts.md) | Tìm kiếm OpenAlex & Sàng lọc 40 $\rightarrow$ 22 nghiên cứu | `PRM-01` .. `PRM-03` | Mở rộng tập thực phẩm rắn từ 3 lên 11 bài; xác minh thủ công 100% DOI `[1]`–`[22]` (`P01`–`P38`); loại 15 bài phối hợp/TRIS/nông học và tách 3 bài nền (`P03`, `P13`, `P23`). |
| [`02_data_audit_and_tobit_prompts.md`](02_data_audit_and_tobit_prompts.md) | Kiểm toán dữ liệu, Chống lặp giả & Hồi quy kiểm duyệt Tobit MLE | `PRM-04` .. `PRM-07` | Sửa lỗi lặp giả 120 dòng $\rightarrow$ kiến trúc 2 tầng; lọc 8 ô in nhầm ở `P02` và dòng $\text{H}_2\text{O}_2$ mô phỏng ở `P08`; kiểm thử hàm log-likelihood Gaussian Tobit MLE bị chặn phải ($N=22$, $N=16$) vs OLS ($N=14$) và LOSO 16 vòng. |
| [`03_visualization_and_reporting_prompts.md`](03_visualization_and_reporting_prompts.md) | Đồ thị 300 DPI, Slide HUST & Chuẩn hóa Tài liệu Khoa học Mở | `PRM-08` .. `PRM-10` | Kiểm tra độ khớp số liệu 100% trên 5 đồ thị (`fig01`..`fig05`), bộ slide 15 trang nhận diện HUST, Sổ đăng ký tuyên bố (`claims/`) và tài liệu Case Study giáo dục. |

---

## 3. Liên kết Tài liệu Quản trị Liên quan

- Tuyên bố sử dụng AI chi tiết và danh mục 5 lỗi AI đã khắc phục (`ERR-AI-01` .. `ERR-AI-05`): [`../docs/AI_USAGE_DECLARATION.md`](../docs/AI_USAGE_DECLARATION.md)
- Tổng quan y văn và ma trận bằng chứng 22 nghiên cứu đã xác minh DOI: [`../docs/03_LITERATURE_REVIEW_TEMPLATE.md`](../docs/03_LITERATURE_REVIEW_TEMPLATE.md)
- Kế hoạch phân tích thống kê tiền định (SAP): [`../docs/05_STATISTICAL_ANALYSIS_PLAN.md`](../docs/05_STATISTICAL_ANALYSIS_PLAN.md)
