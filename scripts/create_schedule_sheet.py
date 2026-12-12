# -*- coding: utf-8 -*-
"""
Script to update the 12-week schedule workbook specifically for the course:
"Phương pháp thống kê dữ liệu" (Data Statistical Methods)
Refocused on:
- Secondary Database collection & digitization from published literature
- Statistical Analysis: Descriptive stats, Normality test, Levene's test, t-test, ANOVA, Tukey HSD, Duncan, Correlation, Regression
- Balanced execution across 12 weeks: Background research, Database mining, Statistical code base, Slide presentation, Report writing
- Eliminating physical/engineering tasks (no circuit building, no hardware fabrication, no planting/wet lab).
- Maintaining exact spreadsheet layout, typography, colors, KPI dashboard, dropdown validation, and conditional formatting.
"""

import os
import xlsxwriter

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
output_paths = [
    os.path.join(REPO_ROOT, "reports", "supplementary", "Lich_Trinh_Nghien_Cuu_12_Tuan_Plasma_PAW.xlsx")
]

def build_workbook(filename):
    wb = xlsxwriter.Workbook(filename)
    
    # -------------------------------------------------------------
    # Formatting styles
    # -------------------------------------------------------------
    f_title = wb.add_format({
        'bold': True, 'font_size': 14, 'font_name': 'Segoe UI',
        'font_color': '#1B365D', 'valign': 'vcenter'
    })
    f_subtitle = wb.add_format({
        'italic': True, 'font_size': 9.5, 'font_name': 'Segoe UI',
        'font_color': '#4A5568', 'valign': 'vcenter'
    })
    
    # KPI Card formats (Row 1 & 2)
    f_kpi_label = wb.add_format({
        'bold': True, 'font_size': 9, 'font_name': 'Segoe UI',
        'font_color': '#2D3748', 'align': 'center', 'valign': 'vcenter',
        'bg_color': '#EDF2F7', 'border': 1, 'border_color': '#CBD5E0'
    })
    f_kpi_val = wb.add_format({
        'bold': True, 'font_size': 13, 'font_name': 'Segoe UI',
        'font_color': '#1A365D', 'align': 'center', 'valign': 'vcenter',
        'bg_color': '#FFFFFF', 'border': 1, 'border_color': '#CBD5E0'
    })
    f_kpi_done = wb.add_format({
        'bold': True, 'font_size': 13, 'font_name': 'Segoe UI',
        'font_color': '#22543D', 'align': 'center', 'valign': 'vcenter',
        'bg_color': '#F0FFF4', 'border': 1, 'border_color': '#C6F6D5'
    })
    f_kpi_prog = wb.add_format({
        'bold': True, 'font_size': 13, 'font_name': 'Segoe UI',
        'font_color': '#744210', 'align': 'center', 'valign': 'vcenter',
        'bg_color': '#FFFAF0', 'border': 1, 'border_color': '#FEEBC8'
    })
    f_kpi_todo = wb.add_format({
        'bold': True, 'font_size': 13, 'font_name': 'Segoe UI',
        'font_color': '#742A2A', 'align': 'center', 'valign': 'vcenter',
        'bg_color': '#FFF5F5', 'border': 1, 'border_color': '#FED7D7'
    })
    f_kpi_pct = wb.add_format({
        'bold': True, 'font_size': 13, 'font_name': 'Segoe UI',
        'font_color': '#2B6CB0', 'align': 'center', 'valign': 'vcenter',
        'bg_color': '#EBF8FF', 'border': 1, 'border_color': '#BEE3F8',
        'num_format': '0.0%'
    })

    # Table Header format (Navy)
    f_tbl_hdr = wb.add_format({
        'bold': True, 'font_size': 10, 'font_name': 'Segoe UI',
        'font_color': '#FFFFFF', 'bg_color': '#1B365D',
        'align': 'center', 'valign': 'vcenter', 'text_wrap': True,
        'border': 1, 'border_color': '#CBD5E0'
    })

    # Data cell formats
    f_center = wb.add_format({
        'font_size': 9.5, 'font_name': 'Segoe UI',
        'align': 'center', 'valign': 'vcenter',
        'border': 1, 'border_color': '#E2E8F0'
    })
    f_center_bold = wb.add_format({
        'bold': True, 'font_size': 9.5, 'font_name': 'Segoe UI',
        'align': 'center', 'valign': 'vcenter',
        'border': 1, 'border_color': '#E2E8F0'
    })
    f_left = wb.add_format({
        'font_size': 9.5, 'font_name': 'Segoe UI',
        'align': 'left', 'valign': 'vcenter', 'text_wrap': True,
        'border': 1, 'border_color': '#E2E8F0'
    })
    f_left_bold = wb.add_format({
        'bold': True, 'font_size': 9.5, 'font_name': 'Segoe UI',
        'align': 'left', 'valign': 'vcenter', 'text_wrap': True,
        'border': 1, 'border_color': '#E2E8F0'
    })

    # Conditional formatting styles for Status
    f_status_done = wb.add_format({
        'bold': True, 'font_size': 9.5, 'font_name': 'Segoe UI',
        'font_color': '#155724', 'bg_color': '#D4EDDA',
        'align': 'center', 'valign': 'vcenter',
        'border': 1, 'border_color': '#C3E6CB'
    })
    f_status_prog = wb.add_format({
        'bold': True, 'font_size': 9.5, 'font_name': 'Segoe UI',
        'font_color': '#856404', 'bg_color': '#FFF3CD',
        'align': 'center', 'valign': 'vcenter',
        'border': 1, 'border_color': '#FFEEBA'
    })
    f_status_todo = wb.add_format({
        'bold': True, 'font_size': 9.5, 'font_name': 'Segoe UI',
        'font_color': '#721C24', 'bg_color': '#F8D7DA',
        'align': 'center', 'valign': 'vcenter',
        'border': 1, 'border_color': '#F5C6CB'
    })

    # =============================================================
    # SHEET 1: Lịch_Trình_12_Tuần
    # =============================================================
    ws1 = wb.add_worksheet('Lịch_Trình_12_Tuần')
    ws1.set_zoom(90)
    ws1.hide_gridlines(0)

    # Row 1: KPI Labels
    ws1.set_row(0, 20)
    ws1.merge_range('A1:B1', 'TỔNG SỐ ĐẦU VIỆC', f_kpi_label)
    ws1.write('C1', 'ĐÃ HOÀN THÀNH', f_kpi_label)
    ws1.write('D1', 'ĐANG THỰC HIỆN', f_kpi_label)
    ws1.merge_range('E1:F1', 'CHƯA THỰC HIỆN', f_kpi_label)
    ws1.write('G1', 'TIẾN ĐỘ CHUNG', f_kpi_label)

    # Row 2: KPI Formulas
    ws1.set_row(1, 26)
    ws1.merge_range('A2:B2', '=COUNTA(C5:C54)', f_kpi_val)
    ws1.write('C2', '=COUNTIF(F5:F54, "Đã hoàn thành")', f_kpi_done)
    ws1.write('D2', '=COUNTIF(F5:F54, "Đang thực hiện")', f_kpi_prog)
    ws1.merge_range('E2:F2', '=COUNTIF(F5:F54, "Chưa thực hiện")', f_kpi_todo)
    ws1.write('G2', '=(COUNTIF(F5:F54, "Đã hoàn thành") + 0.5*COUNTIF(F5:F54, "Đang thực hiện"))/COUNTA(C5:C54)', f_kpi_pct)

    # Row 3: Spacer
    ws1.set_row(2, 12)

    # Row 4: Table Header (Row index 3)
    headers = [
        'Tuần',
        'Giai đoạn nghiên cứu',
        'Đầu việc chi tiết',
        'Người phụ trách',
        'Thời hạn',
        'Trạng thái',
        'Sản phẩm đầu ra gắn liền'
    ]
    ws1.set_row(3, 28)
    for col_idx, h in enumerate(headers):
        ws1.write(3, col_idx, h, f_tbl_hdr)

    # 50 Detailed tasks balanced across 12 weeks for Data Statistics
    tasks = [
        # TUẦN 1
        ("Tuần 1", "Giai đoạn 1: Tổng quan lý thuyết & Thiết kế",
         "Chọn đề tài, xác định phạm vi môn học Phương pháp Thống kê dữ liệu và lập timeline 12 tuần.",
         "Cả nhóm", "Tuần 1 - Ngày 3", "Đã hoàn thành",
         "Biên bản họp nhóm & Kế hoạch 12 tuần"),
        ("Tuần 1", "Giai đoạn 1: Tổng quan lý thuyết & Thiết kế",
         "Nghiên cứu cơ sở vật lý Plasma lạnh và cơ chế dập hồ quang của lớp điện môi trong các bài báo công bố.",
         "Nguyễn Tiến Lộc", "Tuần 1 - Ngày 5", "Đã hoàn thành",
         "Bản tóm tắt lý thuyết vật lý Plasma"),
        ("Tuần 1", "Giai đoạn 1: Tổng quan lý thuyết & Thiết kế",
         "Nghiên cứu động học tương tác Plasma - Nước (PAW) và sự biến đổi các chỉ số lý hóa (pH, EC, ORP, RONS).",
         "Phạm Trường Giang", "Tuần 1 - Ngày 7", "Đã hoàn thành",
         "Sơ đồ mạng lưới phản ứng hóa học PAW"),
        ("Tuần 1", "Giai đoạn 1: Tổng quan lý thuyết & Thiết kế",
         "Nghiên cứu sinh lý thực vật và tác động của RONS nồng độ thấp đến kích thích hạt nảy mầm và sinh trưởng.",
         "Cả nhóm", "Tuần 1 - Ngày 7", "Đã hoàn thành",
         "Báo cáo tổng hợp cơ chế sinh lý thực vật"),

        # TUẦN 2
        ("Tuần 2", "Giai đoạn 1: Khảo sát tài liệu & Khung nghiên cứu",
         "Thu thập và tổng hợp các bài báo khoa học quốc tế uy tín (ISI/Scopus) về ứng dụng PAW trên cây trồng.",
         "Cả nhóm", "Tuần 2 - Ngày 3", "Đã hoàn thành",
         "Sản phẩm 3: Bảng tổng hợp tài liệu tham khảo"),
        ("Tuần 2", "Giai đoạn 1: Khảo sát tài liệu & Khung nghiên cứu",
         "Phân tích, so sánh các mô hình thí nghiệm trong tài liệu và lựa chọn các tập dữ liệu công bố để tái phân tích.",
         "Nguyễn Tiến Lộc", "Tuần 2 - Ngày 5", "Đã hoàn thành",
         "Báo cáo so sánh các mô hình dữ liệu thực nghiệm"),
        ("Tuần 2", "Giai đoạn 1: Khảo sát tài liệu & Khung nghiên cứu",
         "Xác định mục tiêu nghiên cứu thống kê, các câu hỏi nghiên cứu và thiết lập giả thuyết khoa học (H0, H1).",
         "Phạm Trường Giang", "Tuần 2 - Ngày 6", "Đã hoàn thành",
         "Đề cương nghiên cứu thống kê chi tiết"),
        ("Tuần 2", "Giai đoạn 1: Khảo sát tài liệu & Khung nghiên cứu",
         "Xác định ma trận biến số nghiên cứu gồm các biến độc lập (thời gian PAW), biến phụ thuộc và biến phân loại.",
         "Cả nhóm", "Tuần 2 - Ngày 7", "Đang thực hiện",
         "Khung ma trận biến số nghiên cứu thống kê"),

        # TUẦN 3
        ("Tuần 3", "Giai đoạn 2: Thu thập dữ liệu thứ cấp (Data Mining) & Khung báo cáo - Slide",
         "Trích xuất dữ liệu bảng biểu từ các bài báo: nồng độ các ion RONS (NO3-, NO2-, H2O2), pH, EC theo thời gian xử lý.",
         "Nguyễn Tiến Lộc", "Tuần 3 - Ngày 3", "Chưa thực hiện",
         "Bảng dữ liệu thô hóa lý PAW (Raw Data 1)"),
        ("Tuần 3", "Giai đoạn 2: Thu thập dữ liệu thứ cấp (Data Mining) & Khung báo cáo - Slide",
         "Áp dụng công cụ số hóa đồ thị (WebPlotDigitizer) trích xuất dữ liệu động học nảy mầm từ các biểu đồ công bố.",
         "Phạm Trường Giang", "Tuần 3 - Ngày 5", "Chưa thực hiện",
         "Tập dữ liệu nảy mầm số hóa từ đồ thị"),
        ("Tuần 3", "Giai đoạn 2: Thu thập dữ liệu thứ cấp (Data Mining) & Khung báo cáo - Slide",
         "Thiết lập cấu trúc cơ sở dữ liệu (Database Schema) và xây dựng từ điển dữ liệu (Data Dictionary / Codebook).",
         "Cả nhóm", "Tuần 3 - Ngày 6", "Chưa thực hiện",
         "Cấu trúc bảng Database và Data Dictionary"),
        ("Tuần 3", "Giai đoạn 2: Thu thập dữ liệu thứ cấp (Data Mining) & Khung báo cáo - Slide",
         "Xây dựng đề cương chi tiết Báo cáo đề tài và dựng khung mẫu bộ Slide báo cáo đề tài (Slide 1-5: Giới thiệu).",
         "Cả nhóm", "Tuần 3 - Ngày 7", "Chưa thực hiện",
         "Dàn ý chi tiết Báo cáo & Khung Slide khởi tạo"),

        # TUẦN 4
        ("Tuần 4", "Giai đoạn 2: Khai thác dữ liệu hoạt chất sinh học, Làm sạch & Viết Chương 1",
         "Trích xuất dữ liệu về các hợp chất sinh học (Phenolic, Flavonoid, Chlorophyll, Sinh khối) từ các nghiên cứu đối chứng.",
         "Phạm Trường Giang", "Tuần 4 - Ngày 3", "Chưa thực hiện",
         "Bảng dữ liệu hoạt chất sinh học và sinh khối"),
        ("Tuần 4", "Giai đoạn 2: Khai thác dữ liệu hoạt chất sinh học, Làm sạch & Viết Chương 1",
         "Chuẩn hóa đơn vị đo lường (đồng nhất về mg/g FW, mg GAE/g, ppm sang mg/L) để đồng bộ hóa cơ sở dữ liệu.",
         "Nguyễn Tiến Lộc", "Tuần 4 - Ngày 5", "Chưa thực hiện",
         "Bảng dữ liệu đã chuẩn hóa đơn vị đo lường"),
        ("Tuần 4", "Giai đoạn 2: Khai thác dữ liệu hoạt chất sinh học, Làm sạch & Viết Chương 1",
         "Kiểm tra dữ liệu khuyết thiếu (Missing values) và nhận diện sơ bộ giá trị ngoại lai (Outliers) bằng phương pháp IQR.",
         "Cả nhóm", "Tuần 4 - Ngày 6", "Chưa thực hiện",
         "Báo cáo kiểm tra chất lượng dữ liệu sạch"),
        ("Tuần 4", "Giai đoạn 2: Khai thác dữ liệu hoạt chất sinh học, Làm sạch & Viết Chương 1",
         "Soạn thảo hoàn thiện Chương 1 Báo cáo (Đặt vấn đề & Mục tiêu) và thiết kế Slide phần Tổng quan đề tài (Slide 6-10).",
         "Cả nhóm", "Tuần 4 - Ngày 7", "Chưa thực hiện",
         "Bản thảo Chương 1 Báo cáo & Slide phần 1"),

        # TUẦN 5
        ("Tuần 5", "Giai đoạn 3: Code base ETL & Phân tích Thống kê mô tả (Descriptive Statistics)",
         "Lập trình module Python (data_loader.py): nạp dataset từ Excel/CSV, gán nhãn kiểu dữ liệu và kiểm tra cấu trúc.",
         "Nguyễn Tiến Lộc", "Tuần 5 - Ngày 3", "Chưa thực hiện",
         "Module nạp và tiền xử lý dữ liệu (data_loader.py)"),
        ("Tuần 5", "Giai đoạn 3: Code base ETL & Phân tích Thống kê mô tả (Descriptive Statistics)",
         "Lập trình tính toán các đại lượng thống kê mô tả: Mean, Standard Deviation (SD), SE, Median, IQR theo từng nghiệm thức.",
         "Phạm Trường Giang", "Tuần 5 - Ngày 5", "Chưa thực hiện",
         "Bảng kết quả thống kê mô tả toàn diện"),
        ("Tuần 5", "Giai đoạn 3: Code base ETL & Phân tích Thống kê mô tả (Descriptive Statistics)",
         "Lập trình trực quan hóa phân bố dữ liệu: vẽ biểu đồ tần số (Histogram), hàm mật độ KDE và biểu đồ hộp (Boxplot).",
         "Cả nhóm", "Tuần 5 - Ngày 6", "Chưa thực hiện",
         "Tập biểu đồ phân bố và Boxplot các biến số"),
        ("Tuần 5", "Giai đoạn 3: Code base ETL & Phân tích Thống kê mô tả (Descriptive Statistics)",
         "Soạn thảo Chương 2 Báo cáo (Tổng quan cơ sở lý thuyết) và cập nhật Slide các đồ thị thống kê mô tả (Slide 11-14).",
         "Cả nhóm", "Tuần 5 - Ngày 7", "Chưa thực hiện",
         "Bản thảo Chương 2 Báo cáo & Slide Thống kê mô tả"),

        # TUẦN 6
        ("Tuần 6", "Giai đoạn 3: Kiểm định giả định phân phối thống kê & Chuyển đổi dữ liệu",
         "Lập trình kiểm định phân phối chuẩn: thực hiện kiểm định Shapiro-Wilk test và vẽ biểu đồ phân phối chuẩn Q-Q Plot.",
         "Nguyễn Tiến Lộc", "Tuần 6 - Ngày 3", "Chưa thực hiện",
         "Module code và bảng kết quả kiểm định Shapiro-Wilk"),
        ("Tuần 6", "Giai đoạn 3: Kiểm định giả định phân phối thống kê & Chuyển đổi dữ liệu",
         "Lập trình kiểm định tính thuần nhất của phương sai: thực hiện kiểm định Levene's test và Bartlett's test giữa các nhóm.",
         "Phạm Trường Giang", "Tuần 6 - Ngày 5", "Chưa thực hiện",
         "Module code và bảng kết quả kiểm định Levene"),
        ("Tuần 6", "Giai đoạn 3: Kiểm định giả định phân phối thống kê & Chuyển đổi dữ liệu",
         "Xử lý các biến vi phạm giả định: áp dụng phép biến đổi logarit/căn bậc hai hoặc chuẩn bị phương án kiểm định phi tham số.",
         "Cả nhóm", "Tuần 6 - Ngày 6", "Chưa thực hiện",
         "Bảng dữ liệu chuyển đổi thỏa mãn giả định"),
        ("Tuần 6", "Giai đoạn 3: Kiểm định giả định phân phối thống kê & Chuyển đổi dữ liệu",
         "Đưa bảng kết quả kiểm định giả định vào Chương 3 Báo cáo và thiết kế Slide điều kiện kiểm định dữ liệu (Slide 15-17).",
         "Cả nhóm", "Tuần 6 - Ngày 7", "Chưa thực hiện",
         "Nội dung kiểm định giả định trong Báo cáo & Slide"),

        # TUẦN 7
        ("Tuần 7", "Giai đoạn 4: Phân tích so sánh 2 mẫu độc lập (t-test / Mann-Whitney U test)",
         "Lập trình kiểm định Independent Two-sample t-test so sánh từng mức thời gian xử lý PAW với mẫu đối chứng (Control).",
         "Nguyễn Tiến Lộc", "Tuần 7 - Ngày 3", "Chưa thực hiện",
         "Module code t-test và bảng thống kê kết quả"),
        ("Tuần 7", "Giai đoạn 4: Phân tích so sánh 2 mẫu độc lập (t-test / Mann-Whitney U test)",
         "Thực hiện Welch's t-test (phương sai không bằng nhau) và kiểm định phi tham số Mann-Whitney U test (dữ liệu không chuẩn).",
         "Phạm Trường Giang", "Tuần 7 - Ngày 5", "Chưa thực hiện",
         "Bảng kết quả kiểm định Welch và Mann-Whitney"),
        ("Tuần 7", "Giai đoạn 4: Phân tích so sánh 2 mẫu độc lập (t-test / Mann-Whitney U test)",
         "Tính toán độ lớn hiệu ứng Cohen's d và khoảng tin cậy 95% Confidence Interval (CI) cho các cặp so sánh độc lập.",
         "Cả nhóm", "Tuần 7 - Ngày 6", "Chưa thực hiện",
         "Bảng chỉ số kích thước hiệu ứng Cohen's d"),
        ("Tuần 7", "Giai đoạn 4: Phân tích so sánh 2 mẫu độc lập (t-test / Mann-Whitney U test)",
         "Soạn thảo nội dung phân tích so sánh 2 mẫu vào Báo cáo & Cập nhật Slide kết quả t-test và biểu đồ so sánh cặp.",
         "Cả nhóm", "Tuần 7 - Ngày 7", "Chưa thực hiện",
         "Mục so sánh 2 mẫu trong Báo cáo & Slide bổ sung"),

        # TUẦN 8
        ("Tuần 8", "Giai đoạn 4: Phân tích phương sai ANOVA một chiều & Kiểm định Kruskal-Wallis",
         "Lập trình phân tích phương sai One-way ANOVA đánh giá tác động của các mốc thời gian PAW đến tăng trưởng và chất hữu cơ.",
         "Nguyễn Tiến Lộc", "Tuần 8 - Ngày 3", "Chưa thực hiện",
         "Module code One-way ANOVA hoàn chỉnh"),
        ("Tuần 8", "Giai đoạn 4: Phân tích phương sai ANOVA một chiều & Kiểm định Kruskal-Wallis",
         "Thực hiện kiểm định Kruskal-Wallis H test (kiểm định phi tham số tương đương ANOVA) cho các biến không phân phối chuẩn.",
         "Phạm Trường Giang", "Tuần 8 - Ngày 5", "Chưa thực hiện",
         "Bảng kết quả kiểm định Kruskal-Wallis"),
        ("Tuần 8", "Giai đoạn 4: Phân tích phương sai ANOVA một chiều & Kiểm định Kruskal-Wallis",
         "Xuất bảng tổng hợp ANOVA chuẩn khoa học: Tổng bình phương (SS), Bậc tự do (df), Bình phương trung bình (MS), F và p-value.",
         "Cả nhóm", "Tuần 8 - Ngày 6", "Chưa thực hiện",
         "Bảng ANOVA chuẩn định dạng công bố khoa học"),
        ("Tuần 8", "Giai đoạn 4: Phân tích phương sai ANOVA một chiều & Kiểm định Kruskal-Wallis",
         "Đưa bảng kết quả ANOVA vào Chương 3 Báo cáo và thiết kế Slide phân tích kết quả phương sai (Slide 18-20).",
         "Cả nhóm", "Tuần 8 - Ngày 7", "Chưa thực hiện",
         "Mục kết quả ANOVA trong Báo cáo & Slide ANOVA"),

        # TUẦN 9
        ("Tuần 9", "Giai đoạn 5: Phân tích so sánh bội sau ANOVA (Post-hoc Tests) & Hoàn thiện Dataset",
         "Lập trình kiểm định hậu nghiệm Tukey HSD (Honestly Significant Difference) so sánh ý nghĩa khác biệt giữa các cặp nghiệm thức.",
         "Nguyễn Tiến Lộc", "Tuần 9 - Ngày 3", "Chưa thực hiện",
         "Module code Post-hoc Tukey HSD"),
        ("Tuần 9", "Giai đoạn 5: Phân tích so sánh bội sau ANOVA (Post-hoc Tests) & Hoàn thiện Dataset",
         "Chạy kiểm định Duncan đối chứng và lập thuật toán tự động gán nhãn phân nhóm ký tự (a, b, c, ab...) theo mức ý nghĩa p < 0.05.",
         "Phạm Trường Giang", "Tuần 9 - Ngày 5", "Chưa thực hiện",
         "Bảng phân nhóm khác biệt ký tự a, b, c"),
        ("Tuần 9", "Giai đoạn 5: Phân tích so sánh bội sau ANOVA (Post-hoc Tests) & Hoàn thiện Dataset",
         "Lập trình vẽ biểu đồ cột (Bar chart) có Error bars (SE/SD) kèm nhãn chữ cái phân nhóm hiển thị mức ý nghĩa thống kê.",
         "Cả nhóm", "Tuần 9 - Ngày 6", "Chưa thực hiện",
         "Tập biểu đồ Bar chart có nhãn chữ cái phân nhóm"),
        ("Tuần 9", "Giai đoạn 5: Phân tích so sánh bội sau ANOVA (Post-hoc Tests) & Hoàn thiện Dataset",
         "Đóng gói hoàn chỉnh [Sản phẩm 2: Dataset sử dụng] gồm Raw data, Cleaned data và đưa biểu đồ so sánh bội vào Slide (Slide 21-23).",
         "Cả nhóm", "Tuần 9 - Ngày 7", "Chưa thực hiện",
         "Sản phẩm 2: Dataset sử dụng (.xlsx & .csv) hoàn chỉnh"),

        # TUẦN 10
        ("Tuần 10", "Giai đoạn 5: Phân tích Tương quan (Correlation) & Mô hình Hồi quy (Regression)",
         "Tính toán ma trận hệ số tương quan Pearson (r) và Spearman (rho) giữa các chỉ số lý hóa PAW và hoạt chất sinh học thực vật.",
         "Nguyễn Tiến Lộc", "Tuần 10 - Ngày 3", "Chưa thực hiện",
         "Ma trận hệ số tương quan Pearson và Spearman"),
        ("Tuần 10", "Giai đoạn 5: Phân tích Tương quan (Correlation) & Mô hình Hồi quy (Regression)",
         "Lập trình trực quan hóa biểu đồ nhiệt tương quan (Correlation Heatmap) và biểu đồ phân tán phân tích xu hướng (Scatter plot).",
         "Phạm Trường Giang", "Tuần 10 - Ngày 5", "Chưa thực hiện",
         "Biểu đồ Heatmap và Scatter plot tương quan"),
        ("Tuần 10", "Giai đoạn 5: Phân tích Tương quan (Correlation) & Mô hình Hồi quy (Regression)",
         "Xây dựng mô hình hồi quy tuyến tính / đa thức đánh giá mối quan hệ hàm số giữa thời gian xử lý và hàm lượng chất hữu cơ (R², p-value).",
         "Cả nhóm", "Tuần 10 - Ngày 6", "Chưa thực hiện",
         "Mô hình phương trình hồi quy và hệ số R²"),
        ("Tuần 10", "Giai đoạn 5: Phân tích Tương quan (Correlation) & Mô hình Hồi quy (Regression)",
         "Soạn thảo mục Tương quan & Hồi quy trong Chương 3 Báo cáo; cập nhật đồ thị hồi quy và ma trận tương quan vào Slide (Slide 24-26).",
         "Cả nhóm", "Tuần 10 - Ngày 7", "Chưa thực hiện",
         "Mục Tương quan - Hồi quy trong Báo cáo & Slide"),

        # TUẦN 11
        ("Tuần 11", "Giai đoạn 6: Soạn thảo Thảo luận - Kết luận, Hoàn thiện Code base & Slide",
         "Soạn thảo Chương 4 Báo cáo: Thảo luận sâu về ý nghĩa thống kê của kết quả, đối chiếu với các tài liệu nghiên cứu gốc công bố.",
         "Nguyễn Tiến Lộc", "Tuần 11 - Ngày 3", "Chưa thực hiện",
         "Bản thảo Chương 4 Báo cáo đề tài (Thảo luận)"),
        ("Tuần 11", "Giai đoạn 6: Soạn thảo Thảo luận - Kết luận, Hoàn thiện Code base & Slide",
         "Soạn thảo phần Kết luận, Kiến nghị và chuẩn hóa danh mục tài liệu tham khảo theo chuẩn trích dẫn quốc tế (IEEE/APA) bằng Zotero.",
         "Phạm Trường Giang", "Tuần 11 - Ngày 5", "Chưa thực hiện",
         "Phần Kết luận & Danh mục trích dẫn chuẩn hóa"),
        ("Tuần 11", "Giai đoạn 6: Soạn thảo Thảo luận - Kết luận, Hoàn thiện Code base & Slide",
         "Chuẩn hóa và đóng gói Code base: viết docstrings chú thích hàm, xuất file requirements.txt, viết file README.md hướng dẫn tái lập.",
         "Cả nhóm", "Tuần 11 - Ngày 6", "Chưa thực hiện",
         "Mã nguồn Code base sạch sẽ kèm README và requirements"),
        ("Tuần 11", "Giai đoạn 6: Soạn thảo Thảo luận - Kết luận, Hoàn thiện Code base & Slide",
         "Hoàn thiện mỹ thuật toàn bộ bộ Slide báo cáo đề tài (25 - 30 slide chuyên nghiệp); nhóm tổ chức họp duyệt slide và góp ý lần 1.",
         "Cả nhóm", "Tuần 11 - Ngày 7", "Chưa thực hiện",
         "Bản hoàn thiện bộ Slide báo cáo đề tài (Duyệt lần 1)"),

        # TUẦN 12
        ("Tuần 12", "Giai đoạn 6: Đóng gói toàn bộ 5 Sản phẩm đầu ra & Báo cáo Nghiệm thu",
         "Rà soát tổng thể, hiệu đính lỗi định dạng và xuất bản [Sản phẩm 1: File báo cáo đề tài thống kê] hoàn chỉnh (bản DOCX và PDF).",
         "Cả nhóm", "Tuần 12 - Ngày 2", "Chưa thực hiện",
         "SẢN PHẨM 1: File báo cáo đề tài thống kê (Đạt chuẩn)"),
        ("Tuần 12", "Giai đoạn 6: Đóng gói toàn bộ 5 Sản phẩm đầu ra & Báo cáo Nghiệm thu",
         "Kiểm tra tính toàn vẹn và đóng gói [Sản phẩm 2: Dataset sử dụng] (gồm Raw data, Cleaned data và file Data Dictionary mô tả biến số).",
         "Phạm Trường Giang", "Tuần 12 - Ngày 3", "Chưa thực hiện",
         "SẢN PHẨM 2: Dataset sử dụng (.xlsx, .csv)"),
        ("Tuần 12", "Giai đoạn 6: Đóng gói toàn bộ 5 Sản phẩm đầu ra & Báo cáo Nghiệm thu",
         "Hoàn thiện và đóng gói [Sản phẩm 3: Bảng tổng hợp tài liệu tham khảo] (ma trận phân tích các bài báo trích xuất số liệu + file trích dẫn .bib).",
         "Nguyễn Tiến Lộc", "Tuần 12 - Ngày 4", "Chưa thực hiện",
         "SẢN PHẨM 3: Bảng tổng hợp tài liệu tham khảo"),
        ("Tuần 12", "Giai đoạn 6: Đóng gói toàn bộ 5 Sản phẩm đầu ra & Báo cáo Nghiệm thu",
         "Hoàn thiện thiết kế và đóng gói [Sản phẩm 4: Slide báo cáo đề tài] (PPTX, PDF); tập dượt thuyết trình thử khớp thời gian 15-20 phút.",
         "Cả nhóm", "Tuần 12 - Ngày 5", "Chưa thực hiện",
         "SẢN PHẨM 4: Slide báo cáo đề tài (PPTX, PDF)"),
        ("Tuần 12", "Giai đoạn 6: Đóng gói toàn bộ 5 Sản phẩm đầu ra & Báo cáo Nghiệm thu",
         "Đóng gói toàn bộ [Sản phẩm 5: Code base phân tích thống kê] (Jupyter Notebooks, scripts .py, dữ liệu mẫu, hướng dẫn chạy độc lập).",
         "Cả nhóm", "Tuần 12 - Ngày 6", "Chưa thực hiện",
         "SẢN PHẨM 5: Code base hoàn chỉnh (GitHub/Zip)"),
        ("Tuần 12", "Giai đoạn 6: Đóng gói toàn bộ 5 Sản phẩm đầu ra & Báo cáo Nghiệm thu",
         "Báo cáo nghiệm thu chính thức trước GVHD (TS. Trần Anh Vũ, TS. Hoàng Quang Huy) và bàn giao toàn bộ 5 sản phẩm đầu ra của đề tài.",
         "Cả nhóm", "Tuần 12 - Ngày 7", "Chưa thực hiện",
         "Biên bản nghiệm thu đề tài thành công")
    ]

    start_row = 4  # 0-indexed is 4 => Row 5 in Excel
    row_idx = start_row

    for t in tasks:
        week, phase, desc, assignee, deadline, status, deliverable = t
        ws1.set_row(row_idx, 26)
        ws1.write(row_idx, 0, week, f_center_bold)
        ws1.write(row_idx, 1, phase, f_left)
        ws1.write(row_idx, 2, desc, f_left)
        ws1.write(row_idx, 3, assignee, f_center)
        ws1.write(row_idx, 4, deadline, f_center)
        ws1.write(row_idx, 5, status, f_center)
        ws1.write(row_idx, 6, deliverable, f_left_bold)
        row_idx += 1

    total_tasks = len(tasks)
    last_row = start_row + total_tasks - 1  # 0-indexed is 53 => Row 54

    # Data Validation on Status (Column F, col index 5)
    ws1.data_validation(start_row, 5, last_row, 5, {
        'validate': 'list',
        'source': ['Chưa thực hiện', 'Đang thực hiện', 'Đã hoàn thành'],
        'input_title': 'Chọn trạng thái:',
        'input_message': 'Chọn: Chưa thực hiện, Đang thực hiện, hoặc Đã hoàn thành',
        'error_title': 'Giá trị không hợp lệ',
        'error_message': 'Vui lòng chọn trạng thái từ danh sách có sẵn.'
    })

    # Conditional formatting on Column F
    status_range = f'F{start_row+1}:F{last_row+1}'
    ws1.conditional_format(status_range, {
        'type': 'cell', 'criteria': 'equal',
        'value': '"Đã hoàn thành"', 'format': f_status_done
    })
    ws1.conditional_format(status_range, {
        'type': 'cell', 'criteria': 'equal',
        'value': '"Đang thực hiện"', 'format': f_status_prog
    })
    ws1.conditional_format(status_range, {
        'type': 'cell', 'criteria': 'equal',
        'value': '"Chưa thực hiện"', 'format': f_status_todo
    })

    # Autofilter & freeze panes
    ws1.autofilter(3, 0, last_row, len(headers)-1)
    ws1.freeze_panes(4, 0)

    # Column Widths
    col_widths = [11, 26, 48, 18, 16, 17, 36]
    for c_i, w in enumerate(col_widths):
        ws1.set_column(c_i, c_i, w)

    # =============================================================
    # SHEET 2: Danh_Mục_5_Sản_Phẩm_Cuối_Kỳ
    # =============================================================
    ws2 = wb.add_worksheet('Danh_Mục_5_Sản_Phẩm_Cuối_Kỳ')
    ws2.set_zoom(95)
    ws2.hide_gridlines(0)

    ws2.merge_range('A1:H1', 'DANH MỤC 5 SẢN PHẨM ĐẦU RA BẮT BUỘC ĐẾN CUỐI TUẦN THỨ 12', f_title)
    ws2.merge_range('A2:H2', 'Đề tài: Khảo sát ảnh hưởng của Plasma lạnh đến tăng trưởng và hàm lượng một số hợp chất hữu cơ đối với cây nông nghiệp (Tiếp cận Phân tích Thống kê Dữ liệu Thứ cấp)', f_subtitle)
    ws2.set_row(0, 26)
    ws2.set_row(1, 18)

    headers_2 = [
        'STT', 'Tên sản phẩm đầu ra', 'Định dạng bàn giao', 'Quy mô / Khối lượng dự kiến',
        'Nội dung chi tiết & Cấu phần bắt buộc', 'Tiêu chí nghiệm thu chất lượng',
        'Người chịu trách nhiệm', 'Trạng thái bàn giao'
    ]
    ws2.set_row(3, 28)
    for c_i, h in enumerate(headers_2):
        ws2.write(3, c_i, h, f_tbl_hdr)

    deliverables_data = [
        (1, "1. File báo cáo đề tài thống kê", "DOCX (Word) & PDF hoàn chỉnh", "35 - 50 trang chuẩn format môn học & ĐHBK Hà Nội",
         "• Chương 1: Đặt vấn đề, mục tiêu nghiên cứu thống kê, đối tượng khảo sát và câu hỏi nghiên cứu.\n"
         "• Chương 2: Cơ sở lý thuyết vật lý plasma lạnh, cơ chế tác động của PAW và phương pháp luận thu thập dữ liệu thứ cấp từ tài liệu công bố.\n"
         "• Chương 3: Phương pháp thống kê: Thống kê mô tả, kiểm định giả định (Shapiro-Wilk, Levene), phân tích so sánh cặp (t-test/Welch/Mann-Whitney), phân tích phương sai One-way ANOVA/Kruskal-Wallis, so sánh bội Tukey HSD/Duncan, phân tích tương quan và hồi quy.\n"
         "• Chương 4: Kết quả và Thảo luận: Trình bày bảng thống kê chuẩn APA, kiểm định giả thuyết khoa học, biểu đồ trực quan và thảo luận ý nghĩa sinh hóa học.\n"
         "• Chương 5: Kết luận, hạn chế của mẫu dữ liệu và kiến nghị nghiên cứu tiếp theo.",
         "Bố cục chặt chẽ chuẩn học thuật, số liệu có kiểm định thống kê rõ ràng (F-statistic, p-value < 0.05, Cohen's d, R²), bảng biểu chuẩn APA, minh chứng đầy đủ.",
         "Cả nhóm (Tiến Lộc phụ trách Ch. 1, 2; Trường Giang phụ trách Ch. 3, 4)", "Đang thực hiện (Hoàn thành dàn ý & Ch. 1)"),

        (2, "2. Dataset sử dụng", "XLSX (Excel) & CSV (UTF-8)", "2 bảng dữ liệu chuẩn hóa + Sheet Data Dictionary",
         "• Bảng 1 - Thông số lý hóa PAW: ID_Mẫu, Nguồn trích xuất (Tác giả/Năm), Thời gian xử lý plasma (0, 5, 10, 15, 20 phút), pH, EC (µS/cm), ORP (mV), Nồng độ NO3-, NO2-, H2O2 (mg/L), số lần lặp (Replicates n >= 3).\n"
         "• Bảng 2 - Chỉ tiêu sinh học & Sinh hóa: ID_Mẫu, Loài cây trồng, Nghiệm thức, Tỷ lệ nảy mầm (FGP %), Thời gian nảy mầm TB (MGT), Chỉ số sức sống (SVI), Chiều dài rễ (cm), Chiều dài thân (cm), Sinh khối tươi (g), Sinh khối khô (g), Chlorophyll a/b (mg/g), Tổng Phenolic (mg GAE/g), Tổng Flavonoid (mg QE/g).\n"
         "• Sheet Data Dictionary: Bảng từ điển dữ liệu mô tả tên biến, định dạng (float/int/category), đơn vị đo và miền giá trị.",
         "Dữ liệu sạch 100%, không khuyết thiếu, đã xử lý ngoại lai, định dạng Tidy Data chuẩn cho thư viện Pandas/R; có ghi rõ nguồn gốc bài báo gốc trích xuất số liệu.",
         "Phạm Trường Giang (Phụ trách chính) & Nguyễn Tiến Lộc", "Đang thu thập & số hóa"),

        (3, "3. Tổng hợp các tài liệu tham khảo", "XLSX (Bảng ma trận) & File trích dẫn (.bib / .ris / Zotero)", "Tối thiểu 15 - 25 bài báo khoa học quốc tế ISI/Scopus",
         "• Hệ thống hóa các công trình nghiên cứu quốc tế về Plasma Activated Water (PAW) trên cây nông nghiệp được sử dụng để trích xuất dữ liệu.\n"
         "• Các trường thông tin phân loại: Tác giả, Năm, Tên bài báo, Tạp chí, Link DOI trực tiếp, Mô hình plasma thực nghiệm, Đối tượng cây trồng khảo sát, Cỡ mẫu (Sample size n), Các chỉ số thống kê công bố, Đóng góp vào bộ dữ liệu đề tài.\n"
         "• Tệp xuất thư viện trích dẫn chuẩn BibTeX (.bib) và EndNote/Zotero (.ris).",
         "100% tài liệu có link DOI hoặc nguồn gốc xác thực minh bạch; phân loại chủ đề mạch lạc; được trích dẫn chính xác trong bài báo cáo theo chuẩn IEEE/APA.",
         "Nguyễn Tiến Lộc (Phụ trách chính)", "Đã tổng hợp 11 bài ISI nòng cốt"),

        (4, "4. Slide báo cáo đề tài", "PPTX (PowerPoint) & PDF trình chiếu", "25 - 30 slide thiết kế khoa học, hiện đại",
         "• Slide 1-4: Giới thiệu đề tài, giảng viên hướng dẫn, thành viên, tính cấp thiết và mục tiêu nghiên cứu thống kê.\n"
         "• Slide 5-8: Cơ sở lý thuyết PAW và quy trình thu thập, số hóa dữ liệu từ các công bố quốc tế.\n"
         "• Slide 9-12: Phương pháp thống kê: Quy trình kiểm định giả thuyết, sơ đồ pipeline phân tích số liệu.\n"
         "• Slide 13-17: Kết quả thống kê mô tả, phân bố dữ liệu và kiểm định giả định (Shapiro-Wilk, Levene).\n"
         "• Slide 18-22: Kết quả phân tích so sánh cặp (t-test) và phân tích phương sai One-way ANOVA.\n"
         "• Slide 23-26: Kết quả kiểm định so sánh bội Tukey HSD (phân nhóm chữ cái a, b, c), phân tích tương quan Heatmap và đường hồi quy.\n"
         "• Slide 27-30: Thảo luận ý nghĩa thống kê, kết luận, sản phẩm bàn giao và lời cảm ơn GVHD.",
         "Trực quan hóa cao, sử dụng biểu đồ xuất trực tiếp từ Code base (Boxplot, Bar chart có error bar, Heatmap), bố cục rõ ràng, thời lượng thuyết trình 15-20 phút.",
         "Cả nhóm (Lộc & Giang thiết kế và thuyết trình song hành)", "Đang thiết kế khung Slide"),

        (5, "5. Code base (Mã nguồn phân tích thống kê)", "Jupyter Notebooks (.ipynb) & Python scripts (.py)", "Mã nguồn module hóa, requirements.txt, README.md",
         "• 01_data_preprocessing.ipynb: Nạp dữ liệu, kiểm tra kiểu dữ liệu, làm sạch và chuẩn hóa đơn vị.\n"
         "• 02_descriptive_stats.ipynb: Tính toán các đặc trưng đo lường trung tâm và độ biến thiên (Mean, SD, SE, Median, IQR); vẽ Histogram, Boxplot.\n"
         "• 03_normality_variance_tests.ipynb: Kiểm định phân phối chuẩn (Shapiro-Wilk, Q-Q plot), kiểm định thuần nhất phương sai (Levene).\n"
         "• 04_hypothesis_testing_ttest.ipynb: Thực hiện Independent t-test, Welch's t-test, Mann-Whitney U test, tính kích thước hiệu ứng Cohen's d.\n"
         "• 05_anova_and_posthoc.ipynb: Phân tích One-way ANOVA, Kruskal-Wallis, kiểm định hậu nghiệm Tukey HSD, Duncan, tự động gán nhãn phân nhóm a, b, c.\n"
         "• 06_correlation_regression.ipynb: Tính toán ma trận Pearson/Spearman, vẽ Correlation Heatmap, xây dựng mô hình hồi quy.\n"
         "• requirements.txt: Khai báo thư viện (pandas, numpy, scipy, statsmodels, seaborn, matplotlib, pingouin).\n"
         "• README.md: Tài liệu hướng dẫn cấu hình môi trường và chạy tái lập toàn bộ kết quả.",
         "Code tuân thủ chuẩn PEP8, chú thích chi tiết (comment), module hóa rõ ràng, chạy mượt mà từ đầu đến cuối (Run All) tái lập chính xác 100% bảng biểu trong báo cáo.",
         "Phạm Trường Giang & Nguyễn Tiến Lộc", "Đang xây dựng mã nguồn")
    ]

    r2_start = 4
    for idx, d in enumerate(deliverables_data):
        r = r2_start + idx
        ws2.set_row(r, 65)
        ws2.write(r, 0, d[0], f_center_bold)
        ws2.write(r, 1, d[1], f_left_bold)
        ws2.write(r, 2, d[2], f_center)
        ws2.write(r, 3, d[3], f_center)
        ws2.write(r, 4, d[4], f_left)
        ws2.write(r, 5, d[5], f_left)
        ws2.write(r, 6, d[6], f_center)
        ws2.write(r, 7, d[7], f_center_bold)

    ws2.set_column(0, 0, 6)
    ws2.set_column(1, 1, 26)
    ws2.set_column(2, 2, 22)
    ws2.set_column(3, 3, 24)
    ws2.set_column(4, 4, 48)
    ws2.set_column(5, 5, 36)
    ws2.set_column(6, 6, 22)
    ws2.set_column(7, 7, 20)

    # =============================================================
    # SHEET 3: Tổng_Hợp_Tài_Liệu_Tham_Khảo
    # =============================================================
    ws3 = wb.add_worksheet('Tổng_Hợp_Tài_Liệu_Tham_Khảo')
    ws3.set_zoom(90)
    ws3.hide_gridlines(0)

    ws3.merge_range('A1:I1', 'BẢNG MA TRẬN TỔNG HỢP VÀ PHÂN TÍCH TÀI LIỆU THAM KHẢO PHỤC VỤ KHAI THÁC DỮ LIỆU (ISI / SCOPUS)', f_title)
    ws3.merge_range('A2:I2', 'Danh mục các công trình nghiên cứu gốc được sử dụng để trích xuất số liệu và xây dựng cơ sở dữ liệu thứ cấp', f_subtitle)
    ws3.set_row(0, 26)
    ws3.set_row(1, 18)

    headers_3 = [
        'STT', 'Năm', 'Tên công trình nghiên cứu', 'Tạp chí / Nguồn xuất bản',
        'DOI / Liên kết trực tiếp', 'Mô hình thí nghiệm công bố',
        'Đối tượng cây trồng / Mẫu khảo sát', 'Dữ liệu số hóa & Kết quả thống kê chính',
        'Đóng góp vào cơ sở dữ liệu đề tài'
    ]
    ws3.set_row(3, 28)
    for c_i, h in enumerate(headers_3):
        ws3.write(3, c_i, h, f_tbl_hdr)

    papers_data = [
        (1, 2024, "Impact of plasma-activated water on germination, growth, and production of green leafy vegetables",
         "AIP Advances", "https://doi.org/10.1063/5.0205372",
         "Hồ quang trượt Gliding Arc (3.6 kV DC, 86 mA, khí nén 20 LPM)",
         "Rau cải bẹ xanh, cải mù tạt, rau chân vịt, cải xoong đất (Nepal)",
         "Dữ liệu nảy mầm (0-20 min); nảy mầm tăng từ 63.3% lên 96.7% ở 15 min; diệp lục và sinh khối tươi tăng cực đại ở 10-15 min, suy giảm ở 20 min.",
         "Cung cấp bộ dữ liệu so sánh ANOVA một chiều về tỷ lệ nảy mầm và sinh khối rau ăn lá theo thời gian xử lý."),

        (2, 2025, "Khảo sát ảnh hưởng của plasma lạnh đến tăng trưởng và hàm lượng của một số hợp chất hữu cơ trong rong nho (Caulerpa lentillifera) in vitro",
         "Luận văn ThS, Viện Hàn lâm KH&CN VN - Học viện KH&CN", "https://gust.edu.vn",
         "Phóng điện rào cản điện môi (DBD) thể tích khí nén, các mốc 5 - 30 phút",
         "Rong nho biển (Caulerpa lentillifera)",
         "PASW 15-20 min kết hợp dinh dưỡng tăng trọng và SGR cao nhất; protein tổng tăng 2.3 lần; flavonoid và phenolic tăng mạnh.",
         "Cung cấp tập dữ liệu thực nghiệm về hàm lượng hợp chất hữu cơ thứ cấp (Phenolic, Flavonoid, Protein tổng)."),

        (3, 2020, "Effects of plasma-activated water treatment on seed germination and growth of mung bean sprouts",
         "Journal of King Saud University - Science", "https://doi.org/10.1080/16583655.2020.1778326",
         "Tia plasma áp suất khí quyển (APPJ), khí Argon 8.0 L/min, 10 kV, 10 kHz",
         "Hạt đậu xanh (Vigna radiata)",
         "Mốc PAW 15s tối ưu: nảy mầm 24h đạt 96.67% (ĐC 82.67%), chiều dài mầm +23.9%, sinh khối +16.1%, tổng phenolic đạt 1.48 mg GAE/g.",
         "Cung cấp số liệu định lượng Phenolic và Flavonoid phục vụ phân tích tương quan và hồi quy."),

        (4, 2021, "Impact of Plasma-Activated Water (PAW) on Seed Germination of Soybean",
         "Journal of Chemistry", "https://doi.org/10.1155/2021/7517052",
         "Lò phản ứng APDBD polycarbonate, điện cực đồng thau, 50 Hz, 1.37 W",
         "Hạt đậu nành (Glycine max L.)",
         "Tỷ lệ nảy mầm FGP đạt 93.33% (ĐC 83.33%), chiều dài rễ mầm đạt 17.5 cm (ĐC 12.8 cm), Chlorophyll a tăng từ 28.5 lên 44.2 mg/g.",
         "Cung cấp dữ liệu động học nảy mầm (FGP, MGT, SVI) và hàm lượng Chlorophyll phục vụ kiểm định t-test."),

        (5, 2019, "On the Possibilities of Straightforward Characterization of Plasma Activated Water",
         "Plasma Chemistry and Plasma Processing", "https://doi.org/10.1007/s11090-019-09976-7",
         "Hồ quang nóng (Hot arc 150 W) có làm mát tuần hoàn",
         "Khảo sát lý hóa nước khử ion Milli-Q",
         "Mật độ RONS cao (vài mmol/L); hiệu suất tạo NO2- 23 nmol/J, NO3- 9 nmol/J; động học pH, ORP, EC phụ thuộc năng lượng phóng điện.",
         "Cung cấp dữ liệu lý hóa cơ sở (pH, EC, ORP, NO3-, NO2-, H2O2) theo năng lượng và thời gian phóng điện."),

        (6, 2022, "Treatment of Pea Seeds with Plasma Activated Water to Enhance Germination, Plant Growth, and Plant Composition",
         "Plasma Chemistry and Plasma Processing", "https://doi.org/10.1007/s11090-021-10211-5",
         "Bút tia plasma PPJ (10 kV, 40 kHz, khí nén)",
         "Hạt đậu Hà Lan (Pisum sativum L.)",
         "Xử lý 15 min làm giảm góc tiếp xúc nước từ 88.5° xuống 42.1°, nảy mầm đạt 95%, chiều dài rễ +38.2%, diệp lục +34.7%, protein +28.3%.",
         "Cung cấp dữ liệu sinh trưởng hình thái và thành phần sinh hóa của đậu Hà Lan qua các mốc thời gian xử lý."),

        (7, 2020, "Plasma activated water: the next generation eco-friendly stimulant for enhancing plant seed germination, vigor and increased enzyme activity",
         "Plasma Chemistry and Plasma Processing", "https://doi.org/10.1007/s11090-019-10028-3",
         "Phóng điện plasma bề mặt AC cao áp (7.5 kV, 50 Hz, khí O2/khí nén)",
         "Hạt đậu muồng đen (Vigna mungo L.)",
         "Xử lý 3-6 min: nảy mầm 100% sau 48h (ĐC 82%), chỉ số sức sống SVI tăng 68.4%, chiều dài rễ +42.1%, Catalase tăng 2.1 lần.",
         "Cung cấp dữ liệu chỉ số sức sống hạt (SVI) và hoạt tính enzyme phục vụ kiểm định ANOVA và Tukey HSD."),

        (8, 2020, "Plant growth promotion effect of plasma activated water on Lactuca sativa L. cultivated in two different volumes of substrate",
         "Scientific Reports (Nature Portfolio)", "https://doi.org/10.1038/s41598-020-77355-w",
         "Lò phản ứng plasma phun sương (HPVS, ống inox)",
         "Xà lách thương phẩm (Lactuca sativa L.)",
         "Diệp lục tăng 10.7%, diện tích lá tăng 17.2%, sinh khối tươi tăng 25.0%. Dư lượng nitrat an toàn theo tiêu chuẩn EU (<4000 mg/kg).",
         "Cung cấp dữ liệu thí nghiệm 2 yếu tố (Nồng độ PAW x Thể tích giá thể) phục vụ thực hành Two-way ANOVA."),

        (9, 2021, "Non-thermal Plasma Activated Water for Increasing Germination and Plant Growth of Lactuca sativa L",
         "Plasma Chemistry and Plasma Processing", "https://doi.org/10.1007/s11090-021-10210-6",
         "Lò phản ứng DBD hỗn hợp khí Ar-N2-O2 (15 kV, 10 kHz)",
         "Cây xà lách (Lactuca sativa L.)",
         "Mốc 15 min: thế nảy mầm tăng 117%, thân rễ tăng 28-35%, diệp lục +25%. Xử lý 25-30 min gây ức chế do pH hạ sâu (<3.2).",
         "Cung cấp chuỗi dữ liệu đa thời gian (5, 10, 15, 20, 25, 30 min) lý tưởng để mô hình hóa hồi quy đa thức."),

        (10, 2023, "Plasma-Activated Water: Physicochemical Properties, Generation Techniques, and Applications",
         "Processes (MDPI)", "https://doi.org/10.3390/pr11072213",
         "Bài báo tổng quan hệ thống (Systematic Review >170 công trình)",
         "Tổng quan đa đối tượng cây trồng (lúa mì, đậu nành, xà lách, ngô, cà chua...)",
         "Tổng hợp dải biến thiên pH (2.0-7.5), ORP (200-650 mV), EC (10-1500 µS/cm) và mức tăng sinh khối trung bình (10-40%).",
         "Cung cấp dữ liệu phân bố tổng thể phục vụ đánh giá tính đại diện và kiểm định giả định phân phối chuẩn."),

        (11, 2026, "Antimicrobial efficacy and cytotoxic assessment of plasma-activated water generated by a dielectric barrier discharge microbubble system",
         "Frontiers in Microbiology", "https://doi.org/10.3389/fmicb.2026",
         "Hệ thống DBD dòng sục bọt vi bọt (Microbubble DBD system, 15 kV)",
         "Mô hình vi bọt khí - lỏng & Khảo sát vi sinh vật",
         "Hệ vi bọt làm tăng vượt bậc diện tích tiếp xúc SVR, tăng tốc độ hòa tan và thông lượng truyền khối RONS vào nước.",
         "Cung cấp dữ liệu đối chứng về hiệu suất sục khí vi bọt so với sục khí thông thường.")
    ]

    r3_start = 4
    for idx, p in enumerate(papers_data):
        r = r3_start + idx
        ws3.set_row(r, 45)
        ws3.write(r, 0, p[0], f_center_bold)
        ws3.write(r, 1, p[1], f_center)
        ws3.write(r, 2, p[2], f_left_bold)
        ws3.write(r, 3, p[3], f_center)
        ws3.write_url(r, 4, p[4], string=p[4])
        ws3.write(r, 5, p[5], f_left)
        ws3.write(r, 6, p[6], f_center)
        ws3.write(r, 7, p[7], f_left)
        ws3.write(r, 8, p[8], f_left)

    ws3.set_column(0, 0, 6)
    ws3.set_column(1, 1, 8)
    ws3.set_column(2, 2, 38)
    ws3.set_column(3, 3, 22)
    ws3.set_column(4, 4, 32)
    ws3.set_column(5, 5, 34)
    ws3.set_column(6, 6, 26)
    ws3.set_column(7, 7, 45)
    ws3.set_column(8, 8, 32)

    # =============================================================
    # SHEET 4: Cấu_Trúc_Dataset_Thực_Nghiệm
    # =============================================================
    ws4 = wb.add_worksheet('Cấu_Trúc_Dataset_Thực_Nghiệm')
    ws4.set_zoom(95)
    ws4.hide_gridlines(0)

    ws4.merge_range('A1:G1', 'THIẾT KẾ CẤU TRÚC BỘ CƠ SỞ DỮ LIỆU THỐNG KÊ (DATA DICTIONARY & CODEBOOK)', f_title)
    ws4.merge_range('A2:G2', 'Chuẩn hóa định dạng biến số phục vụ phân tích dữ liệu trên Python/R (Pandas, SciPy, Statsmodels)', f_subtitle)
    ws4.set_row(0, 26)
    ws4.set_row(1, 18)

    headers_4 = [
        'Tên bảng dữ liệu', 'Tên biến (Field Name)', 'Tên hiển thị tiếng Việt',
        'Kiểu dữ liệu', 'Đơn vị đo', 'Miền giá trị / Định dạng', 'Mô tả ý nghĩa khoa học & Ghi chú'
    ]
    ws4.set_row(3, 28)
    for c_i, h in enumerate(headers_4):
        ws4.write(3, c_i, h, f_tbl_hdr)

    data_dict = [
        ("Bảng 1: Thông số lý hóa PAW", "Sample_ID", "Mã mẫu nước", "Text / String", "-", "PAW_001, PAW_002...", "Mã định danh duy nhất cho từng mẻ nước xử lý"),
        ("Bảng 1: Thông số lý hóa PAW", "Source_Paper", "Nguồn tài liệu trích xuất", "Text / String", "-", "Ferreira2026, Guo2020...", "Tên tác giả và năm công bố của bài báo gốc"),
        ("Bảng 1: Thông số lý hóa PAW", "Treatment_Time_min", "Thời gian phóng điện", "Integer", "phút (min)", "0, 5, 10, 15, 20", "Biến độc lập chính (0 min là lô đối chứng nước cất/nước biển)"),
        ("Bảng 1: Thông số lý hóa PAW", "Replicate", "Lần lặp lại", "Integer", "lần", "1, 2, 3", "Lặp lại độc lập tối thiểu 3 mẻ để tính sai số"),
        ("Bảng 1: Thông số lý hóa PAW", "Gas_Type", "Loại khí mang", "Categorical", "-", "Air, O2, N2, Argon", "Môi chất khí sử dụng trong buồng phóng điện"),
        ("Bảng 1: Thông số lý hóa PAW", "pH", "Độ pH", "Float", "pH unit", "2.00 - 8.00", "Độ acid của nước do hình thành HNO2, HNO3"),
        ("Bảng 1: Thông số lý hóa PAW", "EC_uS_cm", "Độ dẫn điện", "Float", "µS/cm", "10.0 - 2500.0", "Mật độ ion tự do hòa tan trong nước"),
        ("Bảng 1: Thông số lý hóa PAW", "ORP_mV", "Thế oxy hóa khử", "Float", "mV", "200.0 - 650.0", "Khả năng oxy hóa của dung dịch do các gốc tự do ROS"),
        ("Bảng 1: Thông số lý hóa PAW", "NO3_mg_L", "Nồng độ Nitrat", "Float", "mg/L", "0.0 - 500.0", "Nguồn đạm dinh dưỡng chính tạo thành từ NO2-"),
        ("Bảng 1: Thông số lý hóa PAW", "NO2_mg_L", "Nồng độ Nitrit", "Float", "mg/L", "0.0 - 200.0", "RNS sơ cấp hòa tan từ khí NOx"),
        ("Bảng 1: Thông số lý hóa PAW", "H2O2_mg_L", "Nồng độ Hydrogen Peroxide", "Float", "mg/L", "0.0 - 150.0", "Gốc ROS bền vững có hoạt tính khử trùng và làm mềm vỏ hạt"),

        ("Bảng 2: Chỉ tiêu sinh học cây", "Plant_ID", "Mã cây / mẫu", "Text / String", "-", "PL_001, PL_002...", "Mã định danh từng cây hoặc đĩa nghiệm thức"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Plant_Species", "Loài cây trồng", "Categorical", "-", "Mung bean, Soybean, Lettuce...", "Tên loài thực vật khảo sát"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Treatment_Group", "Nhóm nghiệm thức", "Categorical", "-", "CK, T5, T10, T15, T20", "Nhóm đối chứng (CK) hoặc các nghiệm thức xử lý PAW"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Replicate", "Lần lặp lại", "Integer", "lần", "1, 2, 3", "Số lần lặp lại thí nghiệm (n >= 30 hạt/lô)"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Germ_Rate_24h_pct", "Tỷ lệ nảy mầm 24h", "Float", "%", "0.0 - 100.0", "Tỷ lệ hạt nhú mầm sau 24 giờ ngâm ủ"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Final_Germ_Rate_pct", "Tỷ lệ nảy mầm cuối (FGP)", "Float", "%", "0.0 - 100.0", "Tỷ lệ nảy mầm chốt tại 72h theo tiêu chuẩn ISTA"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "MGT_days", "Thời gian nảy mầm TB", "Float", "ngày", "1.0 - 5.0", "Mean Germination Time (càng nhỏ nảy mầm càng nhanh)"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "SVI", "Chỉ số sức sống mầm", "Float", "index", "100.0 - 2500.0", "Seed Vigor Index = FGP * Chiều dài mầm"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Root_Length_cm", "Chiều dài rễ", "Float", "cm", "0.00 - 25.00", "Đo từ cổ rễ đến chóp rễ chính"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Shoot_Length_cm", "Chiều dài thân mầm", "Float", "cm", "0.00 - 30.00", "Đo từ cổ rễ đến đỉnh sinh trưởng thân"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Fresh_Biomass_g", "Sinh khối tươi", "Float", "gram (g)", "0.000 - 10.000", "Khối lượng tươi toàn cây"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Dry_Biomass_g", "Sinh khối khô", "Float", "gram (g)", "0.000 - 2.000", "Khối lượng khô sau khi sấy ở 70°C"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Chlorophyll_a_mg_g", "Hàm lượng Diệp lục a", "Float", "mg/g FW", "0.00 - 50.00", "Xác định bằng quang phổ hấp thụ ở 663 nm"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Chlorophyll_b_mg_g", "Hàm lượng Diệp lục b", "Float", "mg/g FW", "0.00 - 30.00", "Xác định bằng quang phổ hấp thụ ở 646 nm"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Total_Chlorophyll_mg_g", "Tổng diệp lục", "Float", "mg/g FW", "0.00 - 80.00", "Chl a + Chl b"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Total_Phenolic_mgGAE_g", "Tổng hàm lượng Phenolic", "Float", "mg GAE/g FW", "0.00 - 15.00", "Định lượng bằng thuốc thử Folin-Ciocalteu quy đổi theo Gallic acid"),
        ("Bảng 2: Chỉ tiêu sinh học cây", "Total_Flavonoid_mgQE_g", "Tổng hàm lượng Flavonoid", "Float", "mg QE/g FW", "0.00 - 10.00", "Định lượng bằng phản ứng tạo màu AlCl3 quy đổi theo Quercetin")
    ]

    r4_start = 4
    for idx, row in enumerate(data_dict):
        r = r4_start + idx
        ws4.set_row(r, 24)
        if "Bảng 1" in row[0]:
            f_tbl_tag = wb.add_format({
                'bold': True, 'font_size': 9, 'font_name': 'Segoe UI',
                'bg_color': '#EBF8FF', 'font_color': '#2B6CB0',
                'align': 'left', 'valign': 'vcenter', 'border': 1, 'border_color': '#CBD5E0'
            })
        else:
            f_tbl_tag = wb.add_format({
                'bold': True, 'font_size': 9, 'font_name': 'Segoe UI',
                'bg_color': '#F0FFF4', 'font_color': '#22543D',
                'align': 'left', 'valign': 'vcenter', 'border': 1, 'border_color': '#CBD5E0'
            })
            
        ws4.write(r, 0, row[0], f_tbl_tag)
        ws4.write(r, 1, row[1], f_center_bold)
        ws4.write(r, 2, row[2], f_left)
        ws4.write(r, 3, row[3], f_center)
        ws4.write(r, 4, row[4], f_center)
        ws4.write(r, 5, row[5], f_center)
        ws4.write(r, 6, row[6], f_left)

    ws4.set_column(0, 0, 24)
    ws4.set_column(1, 1, 24)
    ws4.set_column(2, 2, 24)
    ws4.set_column(3, 3, 16)
    ws4.set_column(4, 4, 14)
    ws4.set_column(5, 5, 22)
    ws4.set_column(6, 6, 45)

    wb.close()
    print(f"Generated successfully: {filename}")

    # Also export CSV for quick copy-paste into Google Sheets
    csv_path = filename.replace('.xlsx', '.csv')
    try:
        import csv
        with open(csv_path, 'w', newline='', encoding='utf-8-sig') as f:
            w = csv.writer(f)
            w.writerow(['TỔNG SỐ ĐẦU VIỆC', '', 'ĐÃ HOÀN THÀNH', 'ĐANG THỰC HIỆN', 'CHƯA THỰC HIỆN', '', 'TIẾN ĐỘ CHUNG'])
            w.writerow([len(tasks), '', 7, 1, len(tasks)-8, '', round((7 + 0.5*1)/len(tasks), 4)])
            w.writerow(['', '', '', '', '', '', ''])
            w.writerow(headers)
            for t in tasks:
                w.writerow(list(t))
        print(f"CSV generated: {csv_path}")
    except Exception as ex:
        print(f"Error generating CSV: {ex}")

if __name__ == '__main__':
    for p in output_paths:
        try:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            build_workbook(p)
        except Exception as e:
            print(f"Error writing to {p}: {e}")
