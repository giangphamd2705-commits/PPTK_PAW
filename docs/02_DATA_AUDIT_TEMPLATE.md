# BIỂU MẪU 02: KIỂM TOÁN TOÀN DIỆN DỮ LIỆU (`02_DATA_AUDIT_TEMPLATE.md`)

**Tên đề tài:** Hiệu quả khử khuẩn của nước hoạt hóa plasma (PAW) trên thực phẩm rắn so với môi trường lỏng: Phân tích thứ cấp đa nghiên cứu và hồi quy kiểm duyệt từ 22 nghiên cứu thực nghiệm  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*) — Đại học Bách khoa Hà Nội (2026)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Nhóm sinh viên thực hiện:**  
- Phạm Trường Giang — MSSV: `202414495`  
- Nguyễn Tiến Lộc — MSSV: `202414537`  

**Phiên bản tài liệu:** `v1.0.0` (Đồng bộ 100% tên tệp, cấu trúc `(N, p)` và tên cột với [`data/DATA_DICTIONARY.md`](../data/DATA_DICTIONARY.md) và [`data/data_dictionary.csv`](../data/data_dictionary.csv))

---

## 1. Danh mục Kiểm kê Kho Dữ liệu (Dataset Inventory)

Toàn bộ dữ liệu nghiên cứu được tổ chức chặt chẽ thành hai lớp trong thư mục `data/`: **lớp dữ liệu thô & nhật ký kiểm toán (`data/raw/`)** lưu giữ nguyên bản dữ liệu sàng lọc và các ô lỗi trước khi làm sạch để bảo toàn khả năng truy vết; và **lớp dữ liệu sạch đã chuẩn hóa (`data/processed/`)** phục vụ trực tiếp cho kiến trúc phân tích thống kê hai tầng trong `notebooks/01`–`03`.

### 1.1. Bảng kiểm kê đầy đủ 12 tệp dữ liệu chuẩn hóa & siêu dữ liệu (kèm bảng tham khảo Excel gốc)

| STT | Đường dẫn tệp trong kho | Định dạng & Mã hóa | Dung lượng | Tầng lưu trữ | Số bản ghi (`N`) | Số biến (`p`) | Đơn vị quan sát & Vai trò phân tích |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | `data/raw/paw_openalex_screening_40.csv` | CSV (`UTF-8`) | `11,04 KB` | Raw / Audit | `40` | `9` | Nhật ký sàng lọc toàn văn 40 công bố OpenAlex OA (2016–2026): `22 KEEP_QUANTITATIVE`, `3 KEEP_BACKGROUND`, `15 DROP`. |
| 2 | `data/raw/paw_supplementary_agronomy_11.csv` | CSV (`UTF-8`) | `23,45 KB` | Raw / Ref | `11` | `10` | Chuẩn hóa 11 tài liệu tham khảo bổ trợ PAW nông sinh học & hóa lý RONS từ `reports/supplementary/Phan_tich_tai_lieu_tham_khao_PAW.xlsx`. |
| 3 | `data/raw/p02_l9_raw_44cells.csv` | CSV (`UTF-8`) | `5,20 KB` | Raw / Audit | `44` | `11` | Bảng 5 gốc của `P02` (Royintarat et al., 2020) gồm 36 ô sạch + **8 ô `smooth_skin_dup` lỗi nhân bản in ấn** trước khi loại trừ. |
| 4 | `data/raw/p08_raw_conditions.csv` | CSV (`UTF-8`) | `0,53 KB` | Raw / Audit | `6` | `10` | Dữ liệu vi khuẩn $1\text{ slm}$ gốc của `P08` (Rotondo et al., 2025) gồm 5 dòng `PAW_pure` + **1 dòng `Simulated_H2O2_control` ($0,16\ \log_{10}$)** cần loại bỏ. |
| 5 | `data/processed/paw_study_level.csv` | CSV (`UTF-8`) | `6,52 KB` | **Tầng 1 (Chính)** | `22` | `27` | Dữ liệu cấp nghiên cứu độc lập (**1 đại diện chuẩn/bài chống lặp giả**): cân bằng `11` vs `11`; $N=20$ không chặn LOD; $N=16$ Tobit MLE; $N=14$ OLS; cờ cho 5 kịch bản độ nhạy. |
| 6 | `data/processed/paw_master_dataset.csv` | CSV (`UTF-8`) | `31,28 KB` | **Tầng 1–2 (Tổng hợp)** | `120` | `32` | Toàn bộ 120 dòng điều kiện PAW đơn thuần từ 22 nghiên cứu, kèm truy xuất `trace_y_source` (`120/120`), `trace_x_source` (`118/120`), trạng thái `ND` và cờ thăm dò `N=117`, `N=68`, `N=72`. |
| 7 | `data/processed/p02_l9_clean_36cells.csv` | CSV (`UTF-8`) | `2,25 KB` | Tầng 2 (`P02`) | `36` | `13` | 36 ô sạch thiết kế trực giao Taguchi $L_9$ trên thịt gà ($18$ khối ghép cặp `block_id`, $18$ cặp `tissue_pair_block`, OLS 5 biến $\text{VIF}=1,000, R^2=0,908$). |
| 8 | `data/processed/p05_insitu_shell_eggs_4times.csv` | CSV (`UTF-8`) | `0,34 KB` | Tầng 2 (`P05`) | `4` | `11` | 4 mốc thời gian rửa vỏ trứng tại chỗ ($30, 60, 90, 120\text{ s}$) cho Summary One-Way ANOVA (`n_eggs_primary = 6` và độ nhạy bảo thủ `n_eggs_conservative = 3`). |
| 9 | `data/processed/p05_suspension_storage_8rows.csv` | CSV (`UTF-8`) | `0,37 KB` | Tầng 2 (`P05`) | `8` | `8` | 8 cấu hình huyền phù PAW tươi ($0\text{ h}$) và lưu trữ $24\text{ h}$ ở $4^\circ\text{C}$ cho phân tích tương quan `orp_mv` – `log10_reduction` ($r = 0,720$). |
| 10 | `data/processed/p10_factorial_24cells.csv` | CSV (`UTF-8`) | `0,98 KB` | Tầng 2 (`P10`) | `24` | `9` | 24 ô giai thừa cân bằng ($2\text{ đầu phun} \times 4\text{ thể tích} \times 3\text{ mốc thời gian}$) cho Paired $t$ ($k=12$ cặp `pair_id`) & Balanced 2-Way Blocked ANOVA. |
| 11 | `data/processed/p10_2jet_physicochem_15rows.csv` | CSV (`UTF-8`) | `1,15 KB` | Tầng 2 (`P10`) | `15` | `14` | 15 cấu hình 2 đầu phun đo đầy đủ `pH`, `orp_mv`, `h2o2_mg_l`, `o3_mg_l`, `no2_mg_l`, `no3_mg_l` cho tương quan & OLS hóa lý ($R^2 = 0,846$). |
| 12 | `data/data_dictionary.csv` | CSV (`UTF-8`) | `27,16 KB` | Metadata | `160` | `6` | Từ điển dữ liệu dạng bảng máy đọc được, liệt kê đầy đủ `160` cột của 12 tệp CSV (đồng bộ 100% với `data/DATA_DICTIONARY.md` `29,67 KB`). |
| *Phụ trợ* | `reports/supplementary/Phan_tich_tai_lieu_tham_khao_PAW.xlsx` | XLSX (Excel) | `14,86 KB` | Tài liệu nền | `11` | `10` | Bảng tổng hợp Excel gốc 11 công trình PAW nông sinh học & tổng quan RONS, nguồn chuyển đổi sang `paw_supplementary_agronomy_11.csv`. |

### 1.2. Phân rã cấu trúc cỡ mẫu và kiểm soát lặp giả (Anti-Pseudoreplication Structure)
Bảng dữ liệu tổng hợp `data/processed/paw_master_dataset.csv` chứa **$120$ dòng điều kiện** nhưng phân bố số dòng cực kỳ lệch giữa các công bố: riêng hai bài thiết kế yếu tố đầy đủ là `P02` ($36\text{ dòng}$) và `P10` ($27\text{ dòng}$) đã chiếm tới **$63/120$ dòng ($52,5\%$)**, trong khi nhiều bài khác chỉ đóng góp $1\text{–}3$ dòng. Vì vậy, kiểm toán dữ liệu xác lập hai cấp độ đơn vị phân tích rõ ràng:
- **Cấp nghiên cứu độc lập (`paw_study_level.csv`, $N = 22$):** Mỗi bài báo đóng góp duy nhất **1 dòng đại diện chuẩn** (`is_primary_representative = 1`), tạo cấu trúc cân bằng hoàn hảo **`11` Huyền phù/Tại chỗ vs. `11` Thực phẩm rắn tạo sẵn** (`N = 20` không bị chặn LOD; `N = 16` có đủ đồng thời `pH` và `contact_time_min` cho Tobit MLE; `N = 14` cho OLS). Tính vững của quy tắc chọn đại diện được lưu sẵn trong hai cột hoán đổi `log10_reduction_alt4` và `log10_reduction_alt6` cùng các cờ đối chứng nước/PBS (`in_water_pbs_7v6`, `in_water_pbs_7v5`).
- **Cấp điều kiện nội bài & thăm dò (`paw_master_dataset.csv` & 5 bảng Tầng 2):** Dùng cho phân tích nội bài có chặn khối (`P02`, `P05`, `P10`) và thống kê thăm dò mô tả không hiệu chỉnh cụm (`in_exploratory_matrix_117`, `in_exploratory_ph_68`, `in_exploratory_ph_72`).

---

## 2. Nguồn gốc Dữ liệu, Bản quyền Mở & Tình trạng Ẩn danh hóa (Provenance, Licensing & Anonymization)

### 2.1. Nguồn gốc và chuỗi truy xuất (Data Provenance)
- **Kho truy xuất sơ cấp:** Cơ sở dữ liệu thư mục học thuật mở **OpenAlex** (giai đoạn `2016–2026`), thu thập qua 2 đợt tìm kiếm có hệ thống (Đợt 1: `26` bài PAW tổng quát `P01`–`P26`; Đợt 2: `14` bài mục tiêu thực phẩm rắn `P27`–`P40`).
- **Phương thức trích xuất:** Đọc trực tiếp từng trang mục *Materials & Methods*, *Results* và các bảng số liệu trên 40 tệp PDF toàn văn Open Access; mọi giá trị kết cục và thông số lý hóa trong `paw_master_dataset.csv` đều gắn tọa độ truy xuất trực tiếp tại hai cột `trace_y_source` và `trace_x_source`.
- **Tài liệu bổ trợ nền tảng:** 11 công trình PAW nông sinh học và tổng quan hóa lý RONS (`paw_supplementary_agronomy_11.csv` / `reports/supplementary/Phan_tich_tai_lieu_tham_khao_PAW.xlsx`) truy xuất từ các tạp chí AIP Advances, Journal of Taibah University for Science, Journal of Chemistry, Plasma Chemistry and Plasma Processing, Scientific Reports, Processes, Journal of Physics D và luận văn Thạc sĩ lưu chiểu tại Học viện KH&CN – Viện Hàn lâm KH&CN Việt Nam (`gust.edu.vn`).

### 2.2. Điều khoản Bản quyền & Cấp phép Mở (Open Access Licensing)
| Nhóm nguồn tài liệu | Số lượng | Giấy phép xuất bản gốc (Licensing) | Quyền tái sử dụng trong dự án học thuật |
| :--- | :---: | :--- | :--- |
| **Các tạp chí Gold OA chuẩn CC BY 4.0** *(Scientific Reports, Foods, Water, Applied Sciences, Coatings, Frontiers in Physics, Plasma Chem. Plasma Process.)* | `15/22` bài chính + `5/11` bài bổ trợ | **Creative Commons Attribution 4.0 International (`CC BY 4.0`)** | Cho phép tự do tải xuống, trích xuất dữ liệu số (TDM), tái phân tích thống kê và chia sẻ lại bảng số liệu sạch kèm ghi công đầy đủ tác giả gốc và DOI. |
| **Các tạp chí OA học thuật CC BY-NC / Springer OA / KMUTNB** *(Food Engineering Progress, IJIAAR, Amrit Research Journal, Food Bioprocess Technol., J. KMUTNB)* | `6/22` bài chính + `5/11` bài bổ trợ | **CC BY-NC 4.0 / Open Access học thuật phi thương mại** | Cho phép đầy đủ mục đích nghiên cứu khoa học, giảng dạy và phân tích thứ cấp phi thương mại tại Đại học Bách khoa Hà Nội kèm trích dẫn nguồn nguyên vẹn. |
| **Bản thảo tiền công bố OA & công bố chính thức (`P04` — Wang et al., 2024)** | `1/22` bài chính | **arXiv Open Access (`arXiv:2407.01035`)** / xuất bản chính thức *Water Research* (`10.1016/j.watres.2024.122541`) | Bản toàn văn đọc kiểm toán hợp lệ từ arXiv OA; đã xác minh chéo DOI xuất bản chính thức và chạy kịch bản độ nhạy loại `P04` (`is_preprint = 1`). |
| **Luận văn Thạc sĩ lưu chiểu quốc gia (`[S02]`)** | `1/11` bài bổ trợ | Tài liệu tham khảo lưu chiểu mở tại `gust.edu.vn` | Chỉ dùng làm tài liệu tham khảo lý thuyết hóa lý PASW, không đưa vào tập dữ liệu định lượng $N=22$. |

### 2.3. Tình trạng Ẩn danh hóa & Dữ liệu Vi sinh Phi-Con người (Anonymization & Non-Human Status)
- **Không chứa dữ liệu cá nhân hay bệnh nhân (Zero Human PII/PHI):** 100% bản ghi trong toàn bộ 12 tệp CSV là dữ liệu đo lường thực nghiệm vi sinh vật học (*S. aureus*, *E. coli*, *Salmonella* Enteritidis, *S.* Typhimurium, *X. campestris*, *A. flavus*, tổng khuẩn hiếu khí APC) trên huyền phù phòng thí nghiệm hoặc mẫu thực phẩm thương phẩm (trứng vỏ, thịt gà, cá chép, tôm, rau quả).
- **Tuân thủ quyền riêng tư & bảo mật:** Không tồn tại bất kỳ thông tin định danh cá nhân (PII), hồ sơ bệnh án điện tử (PHI), mẫu sinh học người hay khóa API/mật khẩu nào trong dữ liệu và mã nguồn. Do đó, bộ dữ liệu hoàn toàn miễn trừ ràng buộc ẩn danh hóa bệnh nhân theo chuẩn **HIPAA / GDPR / Nghị định 13/2023/NĐ-CP** và an toàn tuyệt đối để lưu trữ công khai trên GitHub.

---

## 3. Đánh giá Mức độ Tuân thủ Chuẩn FAIR (Detailed FAIR Compliance Evaluation)

Áp dụng khung tiêu chuẩn quốc tế **FAIR Data Principles** (Wilkinson et al., 2016), mức độ sẵn sàng khoa học mở của bộ dữ liệu PAW được kiểm toán chi tiết theo 4 trụ cột:

| Trụ cột FAIR | Tiêu chí kiểm toán cụ thể trong dự án PAW | Minh chứng thực tế tại kho lưu trữ | Mức đánh giá |
| :--- | :--- | :--- | :---: |
| **F — Findable**<br/>*(Dễ tìm thấy)* | Định danh bền vững toàn cầu (Persistent Identifiers), siêu dữ liệu phong phú, chỉ mục rõ ràng. | 100% (`22/22`) nghiên cứu định lượng chính mang mã **DOI** đã xác minh (`https://doi.org/...`), liên kết 1–1 với `study_id` (`P01`–`P38`), `condition_id` (`Pxx_Cxx`), và cột truy vết nguồn `trace_y_source`, `trace_x_source`. Kho lưu trữ gắn phiên bản chuẩn `v1.0.0`. | **Đạt Xuất sắc (100%)** |
| **A — Accessible**<br/>*(Dễ truy cập)* | Truy cập qua giao thức mở chuẩn hóa (HTTPS/REST), không rào cản trả phí hay DUA đóng. | 100% bài báo nguồn có bản toàn văn Open Access truy cập qua HTTPS (OpenAlex/DOI). Toàn bộ 12 tệp CSV trong `data/` và mã nguồn trong `notebooks/` lưu trực tiếp trên GitHub công khai, có thể tải và chạy ngoại tuyến (*offline*) không cần xác thực API key. | **Đạt Xuất sắc (100%)** |
| **I — Interoperable**<br/>*(Dễ tương tác)* | Định dạng phẳng mở chuẩn hóa, bảng mã ký tự thống nhất, chuẩn hóa đơn vị vật lý – hóa học. | Toàn bộ 12 tệp dữ liệu lưu ở định dạng **CSV mã hóa `UTF-8`**, dấu chấm thập phân quốc tế, tên biến chuẩn `snake_case` khớp 100% giữa CSV, Data Dictionary và Python notebooks. Nồng độ RONS đã quy đổi thống nhất từ $\mu\text{M}$ sang $\text{mg/L}$ ($\text{H}_2\text{O}_2 = 34,0147$; $\text{NO}_2^- = 46,0055$; $\text{NO}_3^- = 62,0049\text{ g/mol}$); thời gian quy đổi chuẩn về `phút` (`contact_time_min`). | **Đạt Xuất sắc (100%)** |
| **R — Reusable**<br/>*(Dễ tái sử dụng)* | Siêu dữ liệu ngữ nghĩa rõ ràng, giấy phép minh bạch, lịch sử làm sạch và quy trình tái lập tất định. | Cung cấp cả [`data/DATA_DICTIONARY.md`](../data/DATA_DICTIONARY.md) và [`data/data_dictionary.csv`](../data/data_dictionary.csv) (160 cột); lưu giữ song song bản thô (`data/raw/`) và bản sạch (`data/processed/`); gắn cờ ngữ nghĩa đầy đủ (`censored_right`, `h2o2_status`, `no2_status`, `ph_scope`, `ph_transferred_flag`, `control_type`); tái lập 100% qua 3 notebook với `random_seed = 42`. | **Đạt Xuất sắc (100%)** |

---

## 4. Kiểm toán Chất lượng Dữ liệu, Dữ liệu Khuyết (MCAR/MAR/MNAR) & Nhật ký Làm sạch

### 4.1. Thống kê tỷ lệ dữ liệu đầy đủ và dữ liệu khuyết theo từng nhóm biến

| Cấp dữ liệu / Tệp CSV | Biến / Nhóm biến trọng tâm | Số bản ghi đầy đủ | Số bản ghi khuyết / chặn | Tỷ lệ khuyết / chặn | Ghi chú phân bố cụ thể |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`paw_master_dataset.csv`** (`N = 120`) | `log10_reduction` & `trace_y_source` ($Y$) | `120 / 120` | `0 / 120` | `0,00%` | Truy xuất biến đầu ra $Y$ đầy đủ 100% (bao gồm các dòng bị chặn phải LOD được lưu cận dưới kèm cờ `censored_right = 1`). |
| **`paw_master_dataset.csv`** (`N = 120`) | `trace_x_source` (Truy xuất hóa lý $X$) | `118 / 120` | `2 / 120` | `1,67%` | 2 dòng lưu trữ ngày 1 của `P01` (`P01_D1_M80`, `P01_D1_25C`) ghi `N/A` do bài gốc không lập bảng hóa lý ngày 1 (tách khỏi `in_exploratory_matrix_117`). |
| **`paw_study_level.csv`** (`N = 22`) | `log10_reduction` & `achieved_3log` | `22 / 22` | `0 / 22` (chặn LOD: `2/22`) | `0,00%` khuyết (`9,09%` bị chặn phải LOD) | 20 bài có giá trị điểm chính xác (`censored_right = 0`); 2 bài huyền phù chạm trần đếm khuẩn lạc (`P15` $\ge 4,0$; `P21` $> 6,0$, `censored_right = 1`, `event_observed = 0`). |
| **`paw_study_level.csv`** (`N = 22`) | Cặp đồng thời `pH` + `contact_time_min` (`in_multivariate_16`) | `16 / 22` | `6 / 22` | `27,27%` | Nhóm Lỏng/Tại chỗ đủ `9/11` (`81,82%`, đã khôi phục $20\text{ phút}$ của `P08` tr. 16; thiếu ở `P04`, `P20`); Nhóm Thực phẩm rắn đủ `7/11` (`63,64%`: `P06, P27, P28, P29, P30, P37, P38`; thiếu đồng bộ cặp ở `P02, P24, P33, P35`). |
| **`paw_master_dataset.csv`** (`N = 120`) | Các chỉ số RONS định lượng (`h2o2_mg_l`, `no2_mg_l`, `no3_mg_l`, `o3_mg_l`, `orp_mv`) | Khác nhau theo bài | Cao trên nhóm `solid_offsite` | $> 50\%$ ở thực phẩm rắn | Phần lớn bài thực phẩm rắn chỉ báo cáo `pH` và thời gian xử lý, không đo đồng bộ 4 gốc RONS; xuất hiện `ND_below_LOD` ở `P06, P14, P20` và khuyết `orp_mv` ở `P26_STORED_1H`. |

### 4.2. Phân loại Cơ chế Khuyết thiếu (MCAR / MAR / MNAR) & Chiến lược Xử lý Chuẩn Thống kê Y sinh

| Cơ chế khuyết thiếu | Biểu hiện cụ thể trong bộ dữ liệu PAW | Rủi ro nếu xử lý sai (Naive Handling) | Chiến lược xử lý chuẩn mực được áp dụng |
| :--- | :--- | :--- | :--- |
| **MCAR**<br/>*(Missing Completely at Random / Lược đo ngẫu nhiên)* | Khuyết `orp_mv` tại dòng lưu trữ $1\text{ h}$ (`P26_STORED_1H`) và khuyết bảng hóa lý ngày 1 ở 2 dòng phụ của `P01` (`P01_D1_M80`, `P01_D1_25C`) do thiết kế đo gốc không lặp lại điện cực ở mốc lưu trữ trung gian. | Mượn giá trị `orp_mv` từ mốc tươi $0\text{ h}$ chép sang mốc $1\text{ h}$ sẽ che giấu hoàn toàn sự phân rã tự nhiên của gốc oxy hóa trong quá trình lưu trữ. | **Giữ nguyên `NaN`**, tuyệt đối không chép/nội suy chéo mốc thời gian; tách 2 dòng `P01` khỏi tập thăm dò `in_exploratory_matrix_117`. |
| **MAR**<br/>*(Missing at Random — phụ thuộc biến quan sát được `matrix_group`)* | Tình trạng không công bố bảng định lượng quang phổ RONS (`h2o2_mg_l`, `no2_mg_l`, `no3_mg_l`, `o3_mg_l`) tập trung mạnh ở nhóm bài báo công nghệ thực phẩm rắn (`solid_offsite`) so với nhóm vật lý plasma pha lỏng (`liquid_or_insitu`). | Ép đưa 4 biến RONS vào mô hình hồi quy toàn kho sẽ làm rụng gần hết nhóm thực phẩm rắn gây sụp đổ cỡ mẫu; hoặc điền khuyết trung bình theo nhóm sẽ tạo đa cộng tuyến giả. | **Phân tầng mô hình hai cấp:** Hồi quy toàn kho (`N = 16`) chỉ dùng cặp đồng biến phổ quát `pH` + `contact_time_min`; còn phân tích định lượng cơ chế RONS ($\text{H}_2\text{O}_2, \text{O}_3, \text{ORP}$) được thực hiện trọn vẹn ở **Tầng 2 nội bài `P10`** (`p10_2jet_physicochem_15rows.csv`, $R^2 = 0,846$). |
| **MNAR — Kiểm duyệt trái hóa học**<br/>*(Left-Censored Chemical `ND`)* | Các giá trị nồng độ $\text{H}_2\text{O}_2$ hoặc $\text{NO}_2^-$ nằm dưới giới hạn phát hiện của máy quang phổ/kit thử (ghi `"ND"` ở `P06`, `P14`, `P20`). | Mã hóa ngây thơ `"ND" = 0` tạo ra điểm gãy giả tạo ở gốc tọa độ, bóp méo trung bình và hệ số góc hồi quy tuyến tính. | Lưu giá trị số là **`NaN`** và mã hóa ngữ nghĩa minh bạch tại hai cột trạng thái **`h2o2_status = ND_below_LOD`** và **`no2_status = ND_below_LOD`**. |
| **MNAR — Kiểm duyệt phải vi sinh tại ngưỡng phát hiện LOD**<br/>*(Informative Right-Censoring — TRỌNG TÂM)* | Hai nghiên cứu huyền phù lỏng đạt mức diệt khuẩn triệt để dưới giới hạn đếm khuẩn lạc trên đĩa thạch: `P15` ($\ge 4,0\ \log_{10}$) và `P21` ($> 6,0\ \log_{10}$), được gắn cờ `censored_right = 1`, `event_observed = 0`. | **(1) Loại bỏ hoàn toàn (*Complete-case deletion* như OLS $N=14$):** Gây **thiên kiến cắt cụt (*truncation bias*)** làm giảm giả tạo nhóm lỏng, kéo $\beta_{\text{rắn}}$ từ $-1,998$ về $-1,720$ và đánh mất ý nghĩa kiểm định $F$ tổng thể ($p = 0,1832$).<br/>**(2) Gán cứng cận LOD làm điểm chính xác:** Đánh giá thấp kỳ vọng thực và bóp méo phương sai. | **Bảo toàn trọn vẹn thông tin kiểm duyệt phải** thông qua: (i) đường cong vượt ngưỡng **Kaplan–Meier**, kiểm định **Log-Rank** & **Peto–Prentice** ($N = 22$); (ii) **Hồi quy kiểm duyệt Gaussian Tobit MLE** ($N = 22$ hai nhóm và $N = 16$ đa biến) đưa trực tiếp hàm sống còn $1 - \Phi\big((C_i - \mathbf{x}_i^\top\boldsymbol{\beta})/\sigma\big)$ vào hàm log-likelihood; và (iii) bảng chéo nhị phân `achieved_3log` ($\ge 3,0\ \log_{10}$) hoàn toàn chính xác 100% cho cả `P15` và `P21`. |

### 4.3. Nhật ký Làm sạch Dữ liệu Nhiễu, Lỗi Chế bản & Kiểm toán Điểm Ngoại lai (Data Cleaning & Outlier Audit Log)

1. **Loại bỏ 8 ô lỗi nhân bản cột in ấn trong `P02` (Royintarat et al., 2020 [2]):**
   - *Phát hiện:* Kiểm toán thủ công Bảng 5 (tr. 12 PDF gốc) phát hiện 8 ô thuộc cột da gà trơn (`smooth_skin_dup` trong `data/raw/p02_l9_raw_44cells.csv`) bị nhà xuất bản in lặp giá trị từ cột kế bên.
   - *Xử lý:* Gắn cờ `is_printing_duplicate_drop = 1`, loại hoàn toàn 8 ô lỗi, giữ chính xác **36 ô sạch** (`data/processed/p02_l9_clean_36cells.csv`: `muscle` + `rough_skin`, 18 khối $L_9$), khôi phục tính trực giao tuyệt đối ($\text{VIF} = 1,000$).
2. **Loại bỏ dòng dung dịch $\text{H}_2\text{O}_2$ hóa học mô phỏng & khôi phục thời gian tiếp xúc trong `P08` (Rotondo et al., 2025 [6]):**
   - *Phát hiện:* Tập thô `data/raw/p08_raw_conditions.csv` (6 dòng) có 1 dòng đối chứng hóa chất $\text{H}_2\text{O}_2$ pha thủ công (`Simulated_H2O2_control`, giảm $0,16\ \log_{10}$), không phải PAW tạo bởi plasma; đồng thời thời gian ủ $20\text{ phút}$ chỉ ghi trong văn bản tr. 16 mà không ghi trong bảng.
   - *Xử lý:* Gắn cờ `is_simulated_h2o2_drop = 1` loại bỏ dòng mô phỏng, giữ 5 dòng `PAW_pure` và ghi nhận chính xác `contact_time_min = 20.0`, mở khóa `P08` tham gia mô hình Tobit đa biến $N = 16$.
3. **Kiểm toán ghép cặp thông số `pH`, đối chứng nền và thang kit đo quang (`P05`, `P10`, `P21`, `P28`):**
   - `P05`: Giá trị $\text{pH } 3,13$ của thí nghiệm vỏ trứng Bảng 2 được tác giả suy chiếu từ cấu hình chuẩn $60\text{ W} - 20\text{ phút}$ ở Bảng 1 $\rightarrow$ gắn cờ `ph_transferred_flag = 1` (`ph_scope = transferred_from_Table1_60W_20min`) và chạy kịch bản độ nhạy loại `P05` (Tobit $N = 15$: $\beta_{\text{rắn}} = -1,949$, $p = 0,0081$) cùng tách tập thăm dò `in_exploratory_ph_68`.
   - `P28`: Nhánh *E. coli* gây nhiễm trên dâu tây có thiết kế đối chứng nước vô trùng tr. 5 nhưng Hình 3 không tách riêng mật độ cột nước tại mốc $15\text{ phút}$ $\rightarrow$ gắn nhãn `control_type = water_unreported_15m` và kiểm định song song cả hai tập độ nhạy đối chứng nước/PBS (`in_water_pbs_7v6` và `in_water_pbs_7v5`).
   - `P10`: Xác minh 27 cấu hình phân biệt (`24` Bảng 2 + `3` Bảng 3), cố định hằng số `num_jets = 2` (loại khỏi biến dự báo OLS hóa lý trên 15 ô) và xác nhận tỷ lệ `no2_mg_l > no3_mg_l` phù hợp hoàn toàn với dải đo kit quang HACH mô tả tại mục §2.4.4 bài gốc.
4. **Kiểm toán giá trị ngoại lai & điểm đòn bẩy (Outliers & Leverage Assessment):**
   - Các giá trị nằm ở hai đầu biên phân bố — gồm `P33` (phi-lê cá chép: $-0,01\ \log_{10}$ do dịch cơ cá giàu đạm dập tắt hoàn toàn PAW tạo sẵn), `P11` (huyền phù lỏng: $0,80\ \log_{10}$ do tác giả cố ý dùng PAW nhẹ $\text{pH } 3,5$ để thử hiệp đồng PEF), và `P37` (dâu tây: $\text{pH } 4,06$) — đều đã được đối chiếu xác thực trên PDF gốc là **biến thiên thực nghiệm có thật**, tuyệt đối **không loại bỏ tùy tiện**.
   - Độ nhạy trước điểm ảnh hưởng được kiểm soát chặt bằng khoảng cách Cook ($\max \text{Cook's } d = 0,713 < 1,0$ ở OLS $N=14$; $\max \text{Cook's } d = 0,122$ ở `P02` $N=36$) và kiểm chứng rút từng nghiên cứu **LOSO toàn kho** qua cả 16 vòng Tobit ($\beta_{\text{rắn}} \in [-2,331;\ -1,787]$, mọi Wald $p \le 0,0148$), khẳng định không có bất kỳ nghiên cứu ngoại lai đơn lẻ nào chi phối kết luận.
