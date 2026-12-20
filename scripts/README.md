# Thư mục Tiện ích Tự động hóa Báo cáo (`scripts/`)

Thư mục này chứa các script Python hỗ trợ xuất bảng tài liệu tham khảo bổ trợ, bảng kế hoạch dự án 12 tuần và bộ slide thuyết trình theo chuẩn nhận diện Đại học Bách khoa Hà Nội (HUST):

| Tệp script | Chức năng | Tệp đầu ra đích |
| :--- | :--- | :--- |
| `generate_ieee_report_docx.py` | Xuất báo cáo hoàn chỉnh chuẩn hội nghị IEEE hai cột khổ A4 (5 trang, đầy đủ 22 tài liệu tham khảo chuẩn IEEE, 2 bảng và 4 hình đơn cột). | `../reports/Bao_Cao_IEEE_PAW_HUST.docx` |
| `generate_ieee_outline_docx.py` | Xuất sườn dàn ý chi tiết báo cáo chuẩn hội nghị IEEE hai cột khổ A4 phục vụ rà soát cấu trúc. | `../reports/Suon_Bao_Cao_IEEE_PAW_HUST.docx` |
| `generate_hust_paw_slides.py` | Sinh bộ slide báo cáo 15 trang theo chuẩn nhận diện HUST (`#C00000` & `#E09B0E`) từ dữ liệu và đồ thị phân tích thống kê PAW. | `../reports/Bao_Cao_Thong_Ke_PAW_HUST.pptx` |
| `generate_excel.py` | Xuất bảng tổng hợp 11 tài liệu tham khảo nền về hóa lý RONS và an toàn sinh học của PAW. | `../reports/supplementary/Phan_tich_tai_lieu_tham_khao_PAW.xlsx` |
| `create_schedule_sheet.py` | Xuất bảng lịch trình thực hiện dự án phân tích dữ liệu thứ cấp 12 tuần kèm KPI Dashboard. | `../reports/supplementary/Lich_Trinh_Nghien_Cuu_12_Tuan_Plasma_PAW.xlsx` |

> **Ghi chú:** Toàn bộ quy trình phân tích thống kê chính thức, kiểm toán dữ liệu, kiểm định giả thuyết và mô hình hồi quy kiểm duyệt Gaussian Tobit MLE được thực thi độc lập và tái lập 100% trong thư mục [`../notebooks/`](../notebooks/).
