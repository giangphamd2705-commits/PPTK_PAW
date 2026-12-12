# NHẬT KÝ PROMPT 03: TRỰC QUAN HÓA KHOA HỌC, SLIDE HUST & CHUẨN HÓA KHO LƯU TRỮ MỞ

**Liên kết sản phẩm:** [`../reports/Bao_Cao_Cuoi_Ky_PAW_HUST.md`](../reports/Bao_Cao_Cuoi_Ky_PAW_HUST.md) | [`../reports/Bao_Cao_Thong_Ke_PAW_HUST.pptx`](../reports/Bao_Cao_Thong_Ke_PAW_HUST.pptx) | [`../scripts/generate_hust_paw_slides.py`](../scripts/generate_hust_paw_slides.py)

---

## PRM-08 — Thiết kế 5 Đồ thị Khoa học Độ phân giải 300 DPI (`Hình 1` – `Hình 5`)

- **Giai đoạn:** Trực quan hóa kết quả thống kê (Tuần 10)
- **Công cụ:** Google Gemini / Antigravity Assistant + Python `matplotlib`, `seaborn`
- **Lý do sử dụng (`Justification`):** Chuyển hóa các kết quả kiểm định hai tầng thành 5 hình minh họa trực quan đạt chuẩn xuất bản khoa học (300 DPI, phân biệt màu an toàn cho người mù màu, ghi chú rõ điểm bị chặn phải LOD bằng mũi tên/ký hiệu cận dưới và hiển thị khoảng cách hai đường hồi quy Tobit song song).

### Nội dung Prompt (`Prompt Text`)
```text
Viết mã matplotlib (300 DPI, phông chữ tiếng Việt rõ nét, bảng màu học thuật nhất quán: xanh lam/lục cho Huyền phù & Vỏ trứng tại chỗ, đỏ thẫm cho Thực phẩm rắn PAW tạo sẵn) để xuất 5 hình vẽ cho báo cáo:
- Hình 1: Biểu đồ thanh ngang xếp hạng mức giảm log10 CFU của toàn bộ 22 nghiên cứu độc lập (P01..P38), đánh dấu đường nét đứt dọc tại ngưỡng 3,0 log10 (99,9%) và ký hiệu rõ 2 bài chạm trần LOD (P15 >= 4,0; P21 > 6,0).
- Hình 2: Panel (A) Boxplot + Stripplot so sánh 2 nhóm trên tập chính không bị chặn N = 20 (kèm Welch p = 0,0017, MW p = 0,0049, d = 1,78); Panel (B) Đồ thị đường nối cặp (slopegraph) 18 khối L9 của P02 cho thấy E. coli luôn cao hơn S. aureus ở 18/18 cặp.
- Hình 3: Tỷ lệ đạt mốc >= 3,0 log10 ở cấp nghiên cứu độc lập (Panel A: N = 22, 10/11 vs 2/11, Fisher p = 0,0019) đối chiếu với thống kê thăm dò cấp điều kiện (Panel B: N = 117).
- Hình 4: Panel (A) Đường cong vượt ngưỡng Kaplan-Meier trên N = 22 bảo toàn 2 điểm bị chặn phải (Log-Rank p = 0,0001); Panel (B) Đường hồi quy Tobit MLE đa biến (N = 16) theo pH cố định ở thời gian tiếp xúc 10 phút, minh họa khoảng cách beta_solid = -1,998 log10.
- Hình 5: Panel (A) Hiệu ứng thời gian rửa vỏ trứng tại chỗ 30–120s tại P05; Panel (B) Biểu đồ tương tác số đầu phun (1 vs 2 jets) x thể tích nước (200–1000 mL) tại P10.
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Sinh mã vẽ 5 đồ thị nhiều panel, căn chỉnh nhãn trục tiếng Việt, chú thích giá trị $p$-value và xuất ảnh PNG độ phân giải cao (`~2600–2850 × 1230–1860 px`).

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- Kiểm tra từng điểm dữ liệu trên Hình 1 và Hình 4B khớp 100% với bảng số liệu CSV (ví dụ: hai điểm đỏ vượt ngưỡng $3,0\ \log_{10}$ ở Hình 1 đúng là `P28` = 3,13 và `P30` = 3,46; hai điểm bị chặn phải `P15` và `P21` có ký hiệu mũi tên hướng phải rõ ràng).
- Yêu cầu ghi rõ chữ *"thống kê thăm dò theo từng dòng điều kiện riêng lẻ ($N = 117$)"* ở chú thích Hình 3B để người đọc không nhầm lẫn với kiểm định chính thức chống lặp giả ở Hình 3A ($N = 22$).

---

## PRM-09 — Tự động hóa Bộ Slide Báo cáo Chuẩn Nhận diện Đại học Bách khoa Hà Nội (15 Slides)

- **Giai đoạn:** Thiết kế bài thuyết trình bảo vệ dự án (Tuần 11)
- **Công cụ:** Google Gemini / Antigravity Assistant + `python-pptx` + `lxml` (`scripts/generate_hust_paw_slides.py`)
- **Lý do sử dụng (`Justification`):** Chuyển đổi nội dung 12 chủ đề phân tích thống kê sang mẫu slide nhận diện chính thức của Đại học Bách khoa Hà Nội (`#C00000` HUST Crimson & `#E09B0E` HUST Gold) theo phong cách *Assertion–Evidence* (mỗi slide có một câu khẳng định định lượng ở banner trên cùng, bằng chứng bảng/đồ thị bên trái và thẻ chỉ số thống kê bên phải), đồng thời xử lý chuẩn chỉ số dưới/trên ($\log_{10}$, $\text{H}_2\text{O}_2$, $\chi^2$, $10^{-6}$) bằng OpenXML.

### Nội dung Prompt (`Prompt Text`)
```text
Viết script Python bằng python-pptx và lxml (generate_hust_paw_slides.py) kết hợp mẫu nhận diện HUST với dữ liệu & đồ thị báo cáo PAW để xuất bộ slide hoàn chỉnh Bao_Cao_Thong_Ke_PAW_HUST.pptx (15 slides):
- Giữ trang bìa đỏ HUST (Slide 1), tạo trang tiêu đề dự án (Slide 2), 12 slide nội dung Assertion-Evidence (Slides 3–14) và trang cảm ơn HUST (Slide 15).
- Viết hàm chuyển đổi ký hiệu chỉ số dưới/trên Unicode và dấu trừ toán học không ngắt dòng (U+2212) sang thuộc tính baseline OpenXML thật sự để PowerPoint không bao giờ ngắt rời dấu âm khỏi chữ số.
- Xóa tableStyleId mặc định màu xanh của PowerPoint và định dạng viền bảng chuẩn ECMA-376 tông đỏ đô - vàng đồng HUST.
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Sinh tệp `generate_hust_paw_slides.py` (761 dòng) xử lý toàn bộ cấu trúc OpenXML DrawingML (`a:lnL`, `a:lnR`, `a:lnT`, `a:lnB`, `baseline="-25000"` / `"30000"`) và xuất tệp `Bao_Cao_Thong_Ke_PAW_HUST.pptx`.

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- Mở trực tiếp tệp `.pptx` trên Microsoft PowerPoint kiểm tra từng slide từ 1 đến 15: điều chỉnh độ rộng cột 4 ở Slide 7 (`Paired t / Wilcoxon p` = 2,25 inch) để chuỗi `t = 11,67 / p = 7,63×10⁻⁶` nằm gọn trên một dòng, không bị tràn khung hay đè lên footer HUST.

---

## PRM-10 — Chuẩn hóa Hệ điều hành Dự án Khoa học Mở, Sổ đăng ký Tuyên bố & Case Study Giáo dục

- **Giai đoạn:** Đóng gói tái lập & Phát hành `v1.0.0` (Tuần 12)
- **Công cụ:** Antigravity Multi-Agent Workflow + Python `.venv`
- **Lý do sử dụng (`Justification`):** Đồng bộ hóa toàn bộ kho lưu trữ theo đúng kiến trúc 7 thư mục chuẩn của *Sổ tay Hướng dẫn Dự án Học phần* (`docs/`, `data/`, `notebooks/`, `prompts/`, `claims/`, `reports/`, `releases/` + `README.md`), đối chiếu tự động tên biến giữa Từ điển dữ liệu và Notebook, lập Sổ đăng ký tuyên bố khoa học (`claims/CLAIM_REGISTER.md`) và biên soạn Nghiên cứu tình huống giáo dục (`reports/CASE_STUDY_PAW_CENSORED_BIOSTATISTICS.md`).

### Nội dung Prompt (`Prompt Text`)
```text
Hãy rà soát toàn bộ dự án PAW theo đúng Sổ tay Hướng dẫn Dự án Học phần (Mục 1 đến Mục 6):
1. Đảm bảo 100% tên cột trong các tệp CSV tại data/ khớp chính xác với data/DATA_DICTIONARY.md, docs/02, docs/04, docs/05 và mã nguồn trong notebooks/01..03 (random_seed = 42).
2. Xây dựng Sổ đăng ký tuyên bố khoa học tại claims/CLAIM_REGISTER.md (và claim_register.csv) theo nguyên tắc "Không có tuyên bố nào đứng một mình": liên kết mọi kết luận định lượng của báo cáo tới đúng notebook, tệp CSV, bảng/hình báo cáo, bài báo gốc [1]–[22] và chỉ số tin cậy (thống kê kiểm định, p-value, 95% CI, effect size).
3. Biên soạn Case Study giáo dục hoàn chỉnh tại reports/CASE_STUDY_PAW_CENSORED_BIOSTATISTICS.md hướng dẫn sinh viên khóa sau cách phát hiện lặp giả và cài đặt hồi quy kiểm duyệt phải Gaussian Tobit MLE bằng Python.
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Khởi tạo kiến trúc 7 thư mục chuẩn, tài liệu thiết kế `01`–`08`, bộ 3 Jupyter Notebook thực thi đầu-cuối, Sổ đăng ký tuyên bố `C01`–`C18` và Case Study giáo dục kèm mã giải mẫu.

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- Chạy script kiểm증 độc lập trên môi trường ảo `.venv` để xác nhận:
  1. Toàn bộ 3 notebook chạy mượt từ đầu đến cuối không lỗi (`Exit Code 0`) với `random_seed = 42` và tái tạo khớp 100% mọi con số trong Báo cáo & Slide.
  2. Mọi đường dẫn tệp trong `README.md` và `claims/CLAIM_REGISTER.md` đều tồn tại thực tế; tên sinh viên và giảng viên hướng dẫn đã được điền đầy đủ trong bản báo cáo cuối kỳ `reports/Bao_Cao_Cuoi_Ky_PAW_HUST.docx`.
