# NHẬT KÝ PROMPT 01: TÌM KIẾM OPENALEX & SÀNG LỌC Y VĂN CÓ KIỂM CHỨNG (40 → 22 NGHIÊN CỨU)

**Liên kết biểu mẫu:** [`../docs/03_LITERATURE_REVIEW_TEMPLATE.md`](../docs/03_LITERATURE_REVIEW_TEMPLATE.md) | [`../docs/AI_USAGE_DECLARATION.md`](../docs/AI_USAGE_DECLARATION.md)

---

## PRM-01 — Thiết kế Truy vấn OpenAlex Mở rộng Tập Thực phẩm Rắn (Đợt 2)

- **Giai đoạn:** Thu thập dữ liệu thứ cấp (Tuần 2–3)
- **Công cụ:** Google Gemini / Antigravity Assistant + OpenAlex REST API
- **Lý do sử dụng (`Justification`):** Ở đợt thu thập đầu tiên (26 bài PAW Open Access tổng quát), sau khi sàng lọc chỉ còn 3 bài thử nghiệm trên thực phẩm rắn so với 11 bài huyền phù lỏng/vỏ trứng tại chỗ. Cỡ mẫu nhóm rắn $n = 3$ quá nhỏ khiến kiểm định 3 tầng và hồi quy đa biến không đủ bậc tự do và lực thống kê (*statistical power*). Nhóm sử dụng AI để thiết kế truy vấn Boolean có mục tiêu trên OpenAlex nhằm thu thập bổ sung các bài báo thực nghiệm Open Access trên nền thực phẩm rắn mà không gây thiên kiến chọn lọc theo kết quả (*outcome-blind query*).

### Nội dung Prompt (`Prompt Text`)
```text
Chúng tôi đang xây dựng kho dữ liệu thứ cấp Open Access (2016–2026) từ OpenAlex API về hiệu quả bất hoạt vi sinh vật của Nước hoạt hóa plasma (Plasma-Activated Water - PAW).
Đợt 1 (26 PDF) đang bị mất cân bằng mẫu vì đa số là huyền phù vi khuẩn trong ống nghiệm, chỉ có 3 bài trên thực phẩm rắn.
Hãy thiết kế truy vấn lọc OpenAlex API (filter + Boolean search string trên title/abstract, is_oa=true, publication_year:2016-2026, type:article) tập trung vào PAW khử khuẩn trên thực phẩm rắn (thịt gia cầm, thịt bò, cá, tôm/thủy sản, rau ăn lá, rau mầm/giá đỗ, trái cây tươi, đậu phụ/củ cắt tươi).
YÊU CẦU NGHIÊM NGẶT:
1. Tuyệt đối KHÔNG đưa các từ khóa chỉ mức độ hiệu quả (như "high efficacy", "complete inactivation", "low reduction") vào truy vấn để tránh thiên kiến chọn lọc theo biến kết cục Y.
2. Viết script Python xuất danh sách DOI, tiêu đề, năm, tạp chí, URL PDF Open Access để nhóm tải toàn văn kiểm tra thủ công.
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Đề xuất chuỗi truy vấn Boolean kết hợp nhóm thuật ngữ can thiệp `("plasma-activated water" OR "plasma activated water")` VÀ nhóm nền mẫu thực phẩm rắn `("chicken" OR "meat" OR "fillet" OR "fish" OR "shrimp" OR "spinach" OR "lettuce" OR "strawberry" OR "sprouts" OR "bean curd" OR "tofu" OR "fresh-cut" OR "potato")` VÀ nhóm vi sinh `("microbial" OR "inactivation" OR "decontamination" OR "bacteria" OR "CFU" OR "log")`.
- Sinh mã Python gọi endpoint `https://api.openalex.org/works` với bộ lọc `is_oa:true,publication_year:2016-2026`, loại trùng DOI với 26 bài Đợt 1.

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- Nhóm tải trực tiếp **14 tệp PDF toàn văn mới** từ kết quả Đợt 2 (nâng tổng kho thô lên đúng **40 bài PDF Open Access**).
- Kiểm tra thủ công từng DOI trên trình duyệt (`https://doi.org/...`) xác nhận 100% bài báo tồn tại thật trên các nhà xuất bản uy tín (Nature Portfolio *Scientific Reports*, MDPI *Foods* / *Water* / *Applied Sciences* / *Coatings*, Springer *Plasma Chemistry and Plasma Processing* / *Food and Bioprocess Technology*, Frontiers, Korean Society of Food Engineering, v.v.).
- Sau khi đọc toàn văn 14 bài Đợt 2, nhóm giữ lại **8 bài thực phẩm rắn hợp lệ** có nhánh PAW đơn thuần, nâng nhóm Thực phẩm rắn tạo sẵn từ 3 lên **11 bài** — cân bằng hoàn hảo **11 vs 11 ($N = 22$)**!

---

## PRM-02 — Chuẩn hóa Quy tắc Sàng lọc Toàn văn & Phản biện Ngược (40 → 22 Bài)

- **Giai đoạn:** Sàng lọc tiêu chuẩn chọn/loại (Tuần 3–4)
- **Công cụ:** Google Gemini / Antigravity Assistant
- **Lý do sử dụng (`Justification`):** Hỗ trợ hệ thống hóa bảng nhật ký loại trừ/giữ lại cho 40 bài PDF để đảm bảo mọi quyết định `DROP`, `KEEP_BACKGROUND` và `KEEP_QUANTITATIVE` đều nhất quán với 4 tiêu chí tiền định, tránh loại nhầm các bài thực phẩm rắn có hiệu quả bằng 0 hoặc âm nhẹ (như váng đậu `P24` hay thịt gà `P02`).

### Nội dung Prompt (`Prompt Text`)
```text
Dưới đây là ghi chú đọc toàn văn của nhóm trên 40 bài PDF PAW (P01..P40). Hãy giúp chúng tôi lập bảng kiểm toán sàng lọc theo đúng 4 tiêu chí bắt buộc:
(1) PAW vật lý thực nghiệm (loại review và huyết tương máu y học);
(2) Có số liệu định lượng vi sinh quy đổi chính xác sang log10 CFU/mL hoặc log10 CFU/g;
(3) Tách riêng được nhánh PAW đơn thuần khỏi tác nhân phối hợp (axit tannic, siêu âm, PEF, bacteriophage, lớp phủ chitosan, đệm kiềm TRIS pH 7.3);
(4) Không có mâu thuẫn đơn vị/pH nội bộ không giải quyết được.
Hãy kiểm tra phản biện ngược từng trường hợp biên (edge cases) như P03, P04 (preprint vs Water Research), P08 (có dòng H2O2 mô phỏng), P13, P23 để phân loại minh bạch thành 3 nhóm: DROP, KEEP_BACKGROUND, KEEP_QUANTITATIVE.
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Tổng hợp bảng phân loại sơ bộ 40 bài thành 15 bài `DROP`, 3 bài `KEEP_BACKGROUND` (`P03`, `P13`, `P23`) và 22 bài `KEEP_QUANTITATIVE`.
- Đề xuất ghi chú riêng cho các bài có thiết kế phối hợp (như `P02` PAW + siêu âm, `P11` PAW + PEF, `P27` PAW + siêu âm, `P30` PAW + thực khuẩn thể, `P33` PAW + màng phủ chitosan) rằng **chỉ trích xuất các dòng nghiệm thức chỉ dùng PAW đơn thuần (PAW-only arm)**.

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- **Kiểm tra chéo từng PDF bị loại (15 bài `DROP`):** Xác nhận chính xác các bài dùng đệm TRIS giữ $\text{pH} = 7,3$, phối hợp hóa chất không tách riêng nhánh PAW đơn, bài nông học thuần túy chỉ đo chiều dài mầm/diệp lục mà không đếm khuẩn lạc CFU, hoặc bài trùng lặp tập dữ liệu.
- **Kiểm tra 3 bài giữ làm nền (`P03`, `P13`, `P23`):** Xác nhận `P03`, `P13`, `P23` không đưa vào mẫu $N = 22$ vì chỉ báo cáo cận chung trên mô động vật, chỉ số nảy mầm hạt ngày 7, hoặc mâu thuẫn pH nội bộ giữa bảng và lời văn không thể xác minh.
- **Xác minh bài `P04` (`[3]`, Wang et al., 2024):** Đối chiếu bản `arXiv:2407.01035` với bài chính thức trên *Water Research* (`https://doi.org/10.1016/j.watres.2024.122541`) và quyết định bổ sung kịch bản độ nhạy **loại `P04` ($N = 19$)** trong Bảng A1 để đảm bảo tính chặt chẽ tuyệt đối.

---

## PRM-03 — Tóm tắt Bảng Tài liệu Tham khảo Bổ trợ Nông học & Tổng quan PAW (11 Bài)

- **Giai đoạn:** Tổng hợp bối cảnh hóa lý RONS và an toàn sinh học (Tuần 4)
- **Công cụ:** Google Gemini + Script Python `xlsxwriter` (`scripts/generate_excel.py`)
- **Lý do sử dụng (`Justification`):** Chuẩn hóa bảng Excel phân tích 11 tài liệu tham khảo nền về cơ chế tạo gốc RONS (peroxynitrite $\text{ONOOH}$, $\text{H}_2\text{O}_2$, $\text{NO}_2^-/\text{NO}_3^-$) và ngưỡng an toàn sinh học của PAW trên mô thực vật (`Phan_tich_tai_lieu_tham_khao_PAW.xlsx`).

### Nội dung Prompt (`Prompt Text`)
```text
Từ ghi chú trích xuất thủ công của 11 tài liệu tham khảo PAW bổ trợ (cơ chế hóa lý RONS và đáp ứng sinh học thực vật, đã loại bài ngoài phạm vi), hãy viết script Python bằng xlsxwriter xuất tệp Phan_tich_tai_lieu_tham_khao_PAW.xlsx gồm các cột:
No | Tên paper | Năm | Link paper | Dataset | Link dataset | Tóm tắt | Phương pháp | Kết quả | Tiền xử lý.
Mỗi mục Tóm tắt, Phương pháp, Kết quả, Tiền xử lý viết súc tích 1–2 câu học thuật tiếng Việt; cột Dataset giữ nguyên vị trí trang/bảng/hình trong PDF gốc để giảng viên có thể tra cứu ngược ngay lập tức.
```

### Tóm tắt đầu ra của AI (`AI Output Summary`)
- Sinh mã Python tạo bảng Excel định dạng Times New Roman, đóng băng dòng tiêu đề và chèn siêu liên kết DOI trực tiếp cho cả 11 công trình.

### Nhật ký Con người Kiểm chứng & Hiệu đính (`Human Verification`)
- Nhóm mở kiểm tra toàn bộ 11 liên kết DOI/nguồn học thuật và đối chiếu số trang, số bảng/hình ghi trong cột `Dataset` (ví dụ: Trang 604–624 Bảng 1–9 cho bài quang phổ UV-Vis RONS 2019; Trang 4–22 Bảng 1–5 cho bài tổng thuật *J. Phys. D: Appl. Phys.* 2020) khớp 100% với tệp PDF gốc.
