# BIỂU MẪU 04: KẾ HOẠCH ĐẢM BẢO TÍNH TÁI LẬP (`04_REPRODUCIBILITY_PLAN_TEMPLATE.md`)

**Tên đề tài:** Hiệu quả khử khuẩn của nước hoạt hóa plasma (PAW) trên thực phẩm rắn so với môi trường lỏng: Phân tích thứ cấp đa nghiên cứu và hồi quy kiểm duyệt từ 22 nghiên cứu thực nghiệm  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*) — Đại học Bách khoa Hà Nội (2026)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Nhóm sinh viên thực hiện:**  
- Phạm Trường Giang — MSSV: `202414495`  
- Nguyễn Tiến Lộc — MSSV: `202414537`  

**Phiên bản tài liệu:** `v1.0.0` (Đồng bộ 100% nguyên văn với `data/DATA_DICTIONARY.md` và `data/data_dictionary.csv`)

---

## 1. Kiến trúc Kho lưu trữ & Quy trình Quản lý Phiên bản GitHub (Repository & Git Workflow)

### 1.1. Kiến trúc chuẩn 7 thư mục của kho lưu trữ
Kho lưu trữ được tổ chức tuân thủ tuyệt đối Mục 2.1 của *Sổ tay Hướng dẫn Dự án Học phần*:

```text
PPTK_PAW/
├── README.md                                 # Hướng dẫn tổng quan 5 mục bắt buộc (cài đặt & thực thi)
├── requirements.txt                          # Danh sách thư viện Python 3.11 cố định phiên bản
├── .gitignore                                # Loại trừ .venv/, __pycache__/, tệp tạm và khóa bí mật
├── docs/                                     # 8 biểu mẫu thiết kế chuẩn (01..08) + AI_USAGE_DECLARATION.md
├── data/
│   ├── raw/                                  # 4 tệp CSV nguồn/kiểm toán thô (sàng lọc 40 bài, 11 bài nền, P02 thô, P08 thô)
│   ├── processed/                            # 7 tệp CSV sạch (N=22 study-level, 120 master, P02/P05/P10 nội bài)
│   ├── DATA_DICTIONARY.md                    # Từ điển dữ liệu chuẩn dạng Markdown (160 cột / 12 tệp CSV)
│   └── data_dictionary.csv                   # Từ điển dữ liệu dạng bảng cho kiểm chứng tự động bằng Python
├── notebooks/
│   ├── 01_cleaning_and_audit.ipynb           # Bước 1: Kiểm toán sàng lọc 40->22, lọc lỗi P02/P08, missingness & LOD
│   ├── 02_eda_and_descriptive.ipynb          # Bước 2: Thống kê mô tả Bảng 2, Shapiro-Wilk, Levene, biểu đồ EDA
│   └── 03_inference_and_tobit.ipynb          # Bước 3: Welch, MW U, KW, Fisher, Log-Rank, Tobit MLE, LOSO, nội bài
├── prompts/                                  # Toàn bộ lịch sử prompt AI có giải trình mục đích & kiểm chứng
├── claims/                                   # Sổ đăng ký tuyên bố khoa học (CLAIM_REGISTER.md & .csv)
├── reports/                                  # Báo cáo cuối kỳ (DOCX/MD), Slide HUST (PPTX), Case Study & hình ảnh
└── releases/                                 # Hồ sơ đóng gói phát hành v1.0.0 & bảng kiểm 10 hạng mục
```

### 1.2. Quy ước nhánh Git, Commit, Issues, Pull Requests & Releases
1. **Quy ước đặt tên nhánh (Branch Naming Convention):**
   - `main`: Nhánh sản phẩm ổn định (bật quy tắc bảo vệ nhánh — **tuyệt đối không `git push` trực tiếp lên `main`**).
   - `data/<ten-tap-du-lieu>`: Nhánh trích xuất, làm sạch dữ liệu và cập nhật Từ điển dữ liệu (ví dụ: `data/paw-22-studies-schema`).
   - `analysis/<ten-kiem-dinh>`: Nhánh phát triển và chạy kiểm thử Jupyter Notebook thống kê (ví dụ: `analysis/tobit-mle-and-loso`).
   - `docs/<ma-bieu-mau>`: Nhánh biên soạn các biểu mẫu `01`–`08`, `AI_USAGE_DECLARATION.md`, `CLAIM_REGISTER.md` (ví dụ: `docs/01-04-templates`).
   - `fix/<ma-issue>`: Nhánh sửa lỗi dữ liệu, lỗi kiểm định hoặc lỗi định dạng báo cáo/slide (ví dụ: `fix/p02-smooth-skin-duplicates`).
   - `release/v1.0.0`: Nhánh đóng băng mã nguồn, dữ liệu và báo cáo trước khi gắn thẻ (*tag*) phát hành chính thức.
2. **Quy ước thông điệp Commit (Conventional Commits):**
   - Định dạng chuẩn: `<type>(<scope>): <mô tả ngắn gọn>` với các loại `<type>` gồm `data`, `analysis`, `docs`, `feat`, `fix`, `chore`.
   - Ví dụ: `data(p02): drop 8 duplicated smooth_skin printing cells and retain 36 clean L9 rows`; `analysis(nb03): implement right-censored Gaussian Tobit MLE and 16-round LOSO`.
3. **Quy trình Issues, Kanban Board & Pull Requests (PR):**
   - Mọi đầu việc (sàng lọc OpenAlex, làm sạch dữ liệu, viết notebook `01`–`03`, hoàn thiện biểu mẫu `01`–`08`, tạo Claim Register, dựng slide HUST) được tạo thành **GitHub Issue** gán rõ người phụ trách (*Phạm Trường Giang* hoặc *Nguyễn Tiến Lộc*) và theo dõi trên bảng Kanban 4 cột (`To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Review` $\rightarrow$ `Done`) gắn với các **Milestones** theo giai đoạn học phần.
   - Mọi thay đổi trước khi hợp nhất vào `main` đều bắt buộc mở **Pull Request**, liên kết mã Issue (`Closes #<id>`), đính kèm kết quả chạy lại notebook không lỗi và được **ít nhất 01 thành viên còn lại review & approve**.
4. **Đóng gói Phát hành (GitHub Releases):**
   - Tại mốc hoàn thiện cuối kỳ, nhóm gắn thẻ `v1.0.0` (*Annotated Tag*: `git tag -a v1.0.0 -m "Final reproducible PAW release"`), xuất bản **GitHub Release `v1.0.0`** kèm tệp ghi chú phát hành (`releases/v1.0.0_RELEASE_NOTES.md`) và bảng kiểm xác nhận đủ 10 hạng mục (`releases/SUBMISSION_CHECKLIST_VERIFIED.md`).

---

## 2. Quản lý Môi trường Thực thi Python 3.11 `.venv` & `requirements.txt`

### 2.1. Thông số môi trường chuẩn
- **Ngôn ngữ lập trình:** **Python 3.11** (tương thích đa nền tảng Windows 10/11 PowerShell 5.1+, Linux, macOS).
- **Quản lý môi trường cô lập:** Sử dụng môi trường ảo chuẩn `venv` tại thư mục `.venv` trong gốc dự án (được loại trừ khỏi Git qua `.gitignore` để giữ kho gọn nhẹ nhưng tái tạo chính xác 100% từ `requirements.txt`).
- **Hạt giống ngẫu nhiên cố định (Global Deterministic Seed):** Mọi thủ tục có yếu tố ngẫu nhiên (bootstrap 95% CI, kiểm định hoán vị Peto–Prentice, biểu đồ jitter điểm dữ liệu) bắt buộc khóa cố định **`random_seed = 42`** ngay tại ô khởi tạo đầu tiên của từng notebook (`RANDOM_SEED = 42; np.random.seed(42); random.seed(42)`).

### 2.2. Danh mục gói thư viện lõi trong `requirements.txt`
Tệp `requirements.txt` ở thư mục gốc quy định đầy đủ các thư viện phân tích thống kê, tối ưu hóa số, thực thi Jupyter Notebook và xuất tài liệu báo cáo/slide:
- **Tính toán khoa học & Thống kê suy luận:** `numpy`, `pandas`, `scipy` (Welch's $t$, Mann–Whitney $U$, Wilcoxon, Kruskal–Wallis, Fisher's Exact, Pearson $\chi^2$, Shapiro–Wilk, Levene, `scipy.optimize.minimize` BFGS cho Gaussian Tobit MLE), `statsmodels` (OLS, HC3/Clustered SE, VIF, Breusch–Pagan, 2-Way Blocked ANOVA).
- **Trực quan hóa khoa học:** `matplotlib`, `seaborn`, `pillow`.
- **Môi trường thực thi Notebook tái lập:** `jupyter`, `ipykernel`, `nbformat`, `nbclient`, `nbconvert`.
- **Xuất & đọc tài liệu học thuật (Excel, PowerPoint, PDF):** `openpyxl`, `xlsxwriter`, `python-pptx`, `pypdf`, `lxml`, `et_xmlfile`, `typing_extensions`.

---

## 3. Siêu dữ liệu & Từ điển Dữ liệu Đầy đủ (Metadata & Data Dictionary)

> [!IMPORTANT]
> Toàn bộ 12 bảng dữ liệu và **160 biến số** dưới đây được đồng bộ **chính xác 100% nguyên văn** theo tên cột `snake_case` của [`data/DATA_DICTIONARY.md`](../data/DATA_DICTIONARY.md), [`data/data_dictionary.csv`](../data/data_dictionary.csv), các tệp CSV thực tế trong `data/raw/` và `data/processed/`, cũng như mã nguồn trong `notebooks/01`–`03`.

### 3.1. `data/raw/paw_openalex_screening_40.csv` ($N = 40$, $p = 9$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `study_id` | Mã định danh duy nhất của công bố khoa học trong 2 đợt truy vấn OpenAlex (P01..P40) | Nominal | - | `P01..P40` |
| `search_wave` | Đợt truy xuất OpenAlex OA (1 = 26 bài PAW tổng quát; 2 = 14 bài mục tiêu thực phẩm rắn) | Ordinal | đợt | `{1, 2}` |
| `author_year` | Tên tác giả thứ nhất và năm công bố của nghiên cứu | Nominal | - | `Chuỗi ký tự chuẩn APA` |
| `pub_year` | Năm xuất bản chính thức hoặc bản thảo tiền công bố | Continuous | năm | `[2016, 2026]` |
| `title` | Tiêu đề gốc tiếng Anh của bài báo khoa học | Nominal | - | `Chuỗi ký tự UTF-8` |
| `doi` | Định danh số tài liệu (Digital Object Identifier) hoặc mã lưu trữ Open Access đã xác minh | Nominal | - | `10.xxxx/... hoặc arXiv:...` |
| `target_domain` | Nhóm bối cảnh nền mẫu hoặc lĩnh vực ứng dụng chính của công bố | Nominal | - | `{liquid_suspension, egg_insitu, solid_offsite, mixed_or_non_food}` |
| `screening_decision` | Kết quả sàng lọc toàn văn 2 vòng (22 KEEP_QUANTITATIVE, 3 KEEP_BACKGROUND, 15 DROP) | Nominal | - | `{KEEP_QUANTITATIVE, KEEP_BACKGROUND, DROP}` |
| `audit_reason` | Lý do định lượng chấp nhận hoặc tiêu chí loại trừ cụ thể khi đọc toàn văn PDF | Nominal | - | `Chuỗi ký tự mô tả` |

### 3.2. `data/raw/paw_supplementary_agronomy_11.csv` ($N = 11$, $p = 10$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `ref_index` | Số thứ tự tài liệu tham khảo nền tảng về PAW nông sinh học và đặc trưng RONS | Ordinal | - | `[1, 11]` |
| `paper_title` | Tiêu đề bài báo hoặc luận văn tham khảo nền tảng | Nominal | - | `Chuỗi ký tự UTF-8` |
| `pub_year` | Năm công bố của tài liệu tham khảo nền tảng | Continuous | năm | `[2019, 2025]` |
| `paper_link` | Đường dẫn DOI hoặc thông tin lưu trữ học thuật gốc | Nominal | - | `URL / DOI / Luận văn` |
| `dataset_summary` | Mô tả quy mô mẫu, điều kiện hoạt hóa PAW và vị trí bảng biểu trong tài liệu | Nominal | - | `Chuỗi ký tự mô tả` |
| `dataset_tag` | Nhãn phân loại trạng thái dữ liệu trích dẫn | Nominal | - | `{Dataset}` |
| `abstract_vi` | Tóm tắt mục tiêu và bối cảnh sinh học/hóa lý của tài liệu tham khảo | Nominal | - | `Chuỗi ký tự tiếng Việt` |
| `methods_vi` | Cấu hình thiết bị phóng điện plasma và phương pháp thực nghiệm chính | Nominal | - | `Chuỗi ký tự tiếng Việt` |
| `key_findings_vi` | Kết quả định lượng chính và ngưỡng pH/RONS ghi nhận | Nominal | - | `Chuỗi ký tự tiếng Việt` |
| `preprocessing_vi` | Quy trình chuẩn bị mẫu sinh học, nước nguồn và hiệu chuẩn cảm biến | Nominal | - | `Chuỗi ký tự tiếng Việt` |

### 3.3. `data/raw/p02_l9_raw_44cells.csv` ($N = 44$, $p = 11$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `raw_cell_id` | Mã định danh ô dữ liệu thô trích từ Bảng 5 gốc của P02 (Royintarat et al., 2020) | Nominal | - | `P02_RAW_01..P02_RAW_44` |
| `study_id` | Mã nghiên cứu gốc (P02) | Nominal | - | `{P02}` |
| `l9_run` | Số thứ tự nghiệm thức trong mảng trực giao Taguchi L9 (hoặc L4 cho da trơn lỗi in) | Ordinal | lượt | `[1, 9]` |
| `temperature_c` | Nhiệt độ bể ngâm PAW tác động lên mẫu mô thịt/da gà | Continuous | °C | `{4.0, 25.0, 40.0}` |
| `contact_time_min` | Thời gian ngâm mẫu mô gà trong dung dịch PAW đơn thuần | Continuous | phút | `{30.0, 45.0, 60.0}` |
| `thickness_mm` | Độ dày lát cắt mô gà thử nghiệm (1 mm cho da trơn; 2–4 mm cho cơ và da thô) | Continuous | mm | `{1.0, 2.0, 3.0, 4.0}` |
| `bacteria_species` | Chủng vi khuẩn gây nhiễm thử nghiệm (Gram âm E. coli vs Gram dương S. aureus) | Nominal | - | `{E_coli, S_aureus}` |
| `tissue_type_raw` | Loại mô gà theo cột in trong Bảng 5 gốc (gồm 8 ô smooth_skin_dup bị lỗi nhân bản in ấn) | Nominal | - | `{muscle, rough_skin, smooth_skin_dup}` |
| `log10_reduction` | Mức giảm mật độ vi khuẩn sống ở nhánh PAW đơn thuần | Continuous | log10 CFU/mL | `[0.00, 0.60]` |
| `is_printing_duplicate_drop` | Cờ kiểm toán lỗi nhân bản cột in của nhà xuất bản (1 = loại 8 ô da trơn; 0 = giữ 36 ô sạch) | Nominal | - | `{0, 1}` |
| `audit_note` | Ghi chú đối chiếu nguồn Bảng 5 trang 12 PDF gốc của P02 | Nominal | - | `Chuỗi ký tự mô tả` |

### 3.4. `data/raw/p08_raw_conditions.csv` ($N = 6$, $p = 10$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `raw_row_id` | Mã dòng dữ liệu thô trích từ kết quả vi khuẩn 1 slm của P08 (Rotondo et al., 2025) | Nominal | - | `P08_RAW_01..P08_RAW_06` |
| `study_id` | Mã nghiên cứu gốc (P08) | Nominal | - | `{P08}` |
| `treatment_agent` | Loại dung dịch tác động (PAW vật lý đơn thuần so với dung dịch H2O2 hóa học mô phỏng) | Nominal | - | `{PAW_pure, Simulated_H2O2_control}` |
| `activation_time_min` | Thời gian phóng điện plasma hoạt hóa tạo PAW ở lưu lượng khí 1 slm | Continuous | phút | `[0.0, 2.0]` |
| `contact_time_min` | Thời gian tiếp xúc tế bào vi khuẩn với PAW ở nhiệt độ phòng (xác minh trang 16 PDF) | Continuous | phút | `{20.0}` |
| `microorganism` | Chủng vi khuẩn thử nghiệm trong huyền phù (B. amyloliquefaciens hoặc X. campestris) | Nominal | - | `{B_amyloliquefaciens, X_campestris}` |
| `pH` | Độ axit của dung dịch PAW đo tại lưu lượng 1 slm (Bảng 2 của P08) | Continuous | pH | `[2.90, 4.10]` |
| `no2_mg_l` | Nồng độ ion nitrit (NO2-) trong PAW ở lưu lượng 1 slm | Continuous | mg/L | `[1.30, 7.70]` |
| `log10_reduction` | Mức giảm mật độ vi khuẩn sống quan sát được | Continuous | log10 CFU/mL | `[0.16, 5.30]` |
| `is_simulated_h2o2_drop` | Cờ loại trừ dung dịch H2O2 hóa học mô phỏng (1 = loại dòng 0.16; 0 = giữ 5 dòng PAW thuần) | Nominal | - | `{0, 1}` |

### 3.5. `data/processed/paw_study_level.csv` ($N = 22$, $p = 27$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `study_id` | Mã định danh nghiên cứu độc lập trên đồ thị và bảng đối chiếu (P01..P38) | Nominal | - | `22 mã nghiên cứu sạch` |
| `ref_no` | Số thứ tự trích dẫn tương ứng [1]..[22] trong Báo cáo cuối kỳ | Ordinal | - | `[1, 22]` |
| `author_year` | Tác giả thứ nhất và năm công bố | Nominal | - | `Chuỗi ký tự chuẩn APA` |
| `doi` | Định danh DOI Open Access đã kiểm chứng tồn tại thực tế | Nominal | - | `10.xxxx/...` |
| `is_preprint` | Cờ nhận diện bản thảo tiền công bố (1 = P04 arXiv/Water Research; 0 = bài bình duyệt) | Nominal | - | `{0, 1}` |
| `matrix_group` | Biến phân nhóm phơi nhiễm chính cân bằng 11 vs 11 bài (Huyền phù/Tại chỗ vs Thực phẩm rắn off-site) | Nominal | - | `{liquid_or_insitu, solid_offsite}` |
| `is_solid_offsite` | Biến giả nhị phân cho nền thực phẩm rắn tạo sẵn dùng trực tiếp trong hồi quy Tobit MLE & OLS (1 = rắn off-site; 0 = lỏng/tại chỗ) | Nominal | - | `{0, 1}` |
| `stratum` | Biến phân tầng 3 mức nền mẫu – chế độ phóng điện dùng cho Kruskal–Wallis H | Ordinal | - | `{liquid_suspension, egg_insitu, solid_offsite}` |
| `food_submatrix` | Tiểu phân nhóm sinh học của nền mẫu (phân tách mô đạm/lipid, nông sản tự nhiên, nông sản trơn gây nhiễm) | Nominal | - | `{liquid_suspension, egg_insitu, animal_protein_lipid, natural_microbiota_produce, artificial_smooth_produce}` |
| `application_mode` | Phương thức tiếp xúc phóng điện plasma (in_situ = phóng điện liên tục tại chỗ; off_site = dùng PAW tạo sẵn) | Nominal | - | `{in_situ, off_site}` |
| `matrix_detail` | Mô tả chi tiết nền mẫu thực nghiệm (huyền phù, vỏ trứng, thịt gà, cá chép, tôm, dâu tây, xà lách...) | Nominal | - | `Chuỗi ký tự mô tả` |
| `microorganism` | Chủng vi sinh vật đích hoặc hệ vi sinh tổng số (APC/TVC) được đánh giá | Nominal | - | `Chuỗi ký tự vi sinh` |
| `pH` | Độ axit của dung dịch PAW tại cấu hình đại diện (biến đồng biến Z1 trong hồi quy đa biến; NaN nếu không báo cáo) | Continuous | pH | `[1.80, 7.50] hoặc NaN` |
| `ph_transferred_flag` | Cờ đánh dấu pH chuyển bảng từ Bảng 1 của P05 để chạy kịch bản độ nhạy N=15 (1 = P05; 0 = đo trực tiếp) | Nominal | - | `{0, 1}` |
| `contact_time_min` | Thời gian vi sinh vật/thực phẩm tiếp xúc trực tiếp với PAW (biến đồng biến Z2; NaN nếu không tách rõ) | Continuous | phút | `[0.50, 60.0] hoặc NaN` |
| `in_multivariate_16` | Cờ thuộc tập 16 nghiên cứu báo cáo đầy đủ cả pH và contact_time_min cho hồi quy Tobit MLE (N=16) và OLS (N=14) | Nominal | - | `{0, 1}` |
| `control_type` | Loại nhóm đối chứng dùng để tính mức giảm log10 (rửa nước vô trùng/PBS so với mẫu ban đầu chưa rửa) | Nominal | - | `{water_or_pbs, water_unreported_15m, untreated_raw}` |
| `in_water_pbs_7v6` | Cờ thuộc kịch bản độ nhạy đối chứng nước/PBS theo thiết kế (N=13: 7 lỏng/tại chỗ vs 6 rắn, gồm P28) | Nominal | - | `{0, 1}` |
| `in_water_pbs_7v5` | Cờ thuộc kịch bản độ nhạy đối chứng nước/PBS nghiêm ngặt (N=12: 7 lỏng/tại chỗ vs 5 rắn, loại P28) | Nominal | - | `{0, 1}` |
| `log10_reduction` | Biến kết cục chính Y: mức giảm mật độ vi sinh vật sống (lưu cận dưới 4.0 cho P15 và 6.0 cho P21 khi bị chặn phải LOD) | Continuous | log10 CFU | `[-0.50, 7.00]` |
| `censored_right` | Chỉ báo bị chặn phải ngưỡng phát hiện LOD (1 = bị chặn phải P15 >=4.0 & P21 >6.0; 0 = giá trị chính xác) | Nominal | - | `{0, 1}` |
| `event_observed` | Chỉ báo sự kiện quan sát chính xác cho phân tích sống còn Kaplan-Meier / Log-Rank (delta = 1 - censored_right) | Nominal | - | `{0, 1}` |
| `achieved_3log` | Biến kết cục nhị phân đạt ngưỡng khử nhiễm thực tiễn >= 3.0 log10 CFU (>= 99.9% diệt khuẩn) | Nominal | - | `{0, 1}` |
| `log10_reduction_alt4` | Giá trị mức giảm log10 dưới kịch bản độ nhạy S2 (hoán đổi 4 đại diện: P02, P10, P28 APC, P30) | Continuous | log10 CFU | `[-0.50, 7.00]` |
| `log10_reduction_alt6` | Giá trị mức giảm log10 dưới kịch bản độ nhạy S3 (hoán đổi mở rộng 6 đại diện: thêm P08, P28 30m, P38) | Continuous | log10 CFU | `[-0.50, 7.00]` |
| `n_conditions_in_master` | Tổng số dòng điều kiện PAW đơn thuần mà nghiên cứu đóng góp vào tệp 120 điều kiện (minh chứng chống lặp giả) | Continuous | điều kiện | `[1, 36]` |
| `rep_selection_rule` | Quy tắc chọn 1 đại diện chuẩn duy nhất và trích dẫn vị trí bảng/trang trong bài gốc | Nominal | - | `Chuỗi ký tự truy xuất` |

### 3.6. `data/processed/paw_master_dataset.csv` ($N = 120$, $p = 32$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `condition_id` | Mã định danh duy nhất cho từng dòng điều kiện thực nghiệm PAW đơn thuần (120 dòng) | Nominal | - | `Pxx_Cxx` |
| `study_id` | Mã nghiên cứu độc lập gốc (P01..P38) | Nominal | - | `22 mã nghiên cứu sạch` |
| `ref_no` | Số thứ tự trích dẫn [1]..[22] trong Báo cáo cuối kỳ | Ordinal | - | `[1, 22]` |
| `author_year` | Tác giả thứ nhất và năm công bố | Nominal | - | `Chuỗi ký tự chuẩn APA` |
| `doi` | Định danh DOI Open Access của nghiên cứu gốc | Nominal | - | `10.xxxx/...` |
| `matrix_group` | Phân nhóm nền mẫu 2 tầng (liquid_or_insitu vs solid_offsite) | Nominal | - | `{liquid_or_insitu, solid_offsite}` |
| `is_solid_offsite` | Biến giả nhị phân nền thực phẩm rắn tạo sẵn (1 = rắn off-site; 0 = lỏng/tại chỗ) | Nominal | - | `{0, 1}` |
| `stratum` | Phân tầng 3 mức nền mẫu – chế độ phóng điện | Ordinal | - | `{liquid_suspension, egg_insitu, solid_offsite}` |
| `application_mode` | Chế độ áp dụng PAW (in_situ vs off_site) | Nominal | - | `{in_situ, off_site}` |
| `matrix_detail` | Mô tả nền mẫu cụ thể của dòng điều kiện | Nominal | - | `Chuỗi ký tự mô tả` |
| `microorganism` | Chủng vi sinh vật thử nghiệm ở dòng điều kiện | Nominal | - | `Chuỗi ký tự vi sinh` |
| `pH` | Độ axit của PAW tại dòng điều kiện (NaN nếu không đo hoặc không công bố) | Continuous | pH | `[1.80, 7.50] hoặc NaN` |
| `ph_scope` | Phạm vi truy xuất ghép cặp giá trị pH (direct_measured, transferred_from_Table1_60W_20min, summary_level_abstract_p1, not_reported) | Nominal | - | `4 nhãn truy xuất` |
| `orp_mv` | Thế oxy hóa–khử (Oxidation-Reduction Potential) của PAW (NaN nếu không đo) | Continuous | mV | `[200.0, 800.0] hoặc NaN` |
| `h2o2_mg_l` | Nồng độ hydro peroxide (H2O2) quy đổi chuẩn về mg/L (NaN nếu ND hoặc không đo) | Continuous | mg/L | `[0.0, 500.0] hoặc NaN` |
| `h2o2_status` | Trạng thái đo H2O2 nhằm không mã hóa ND thành 0 (measured, ND_below_LOD, not_reported) | Nominal | - | `{measured, ND_below_LOD, not_reported}` |
| `no2_mg_l` | Nồng độ ion nitrit (NO2-) quy đổi chuẩn về mg/L (NaN nếu ND hoặc không đo) | Continuous | mg/L | `[0.0, 200.0] hoặc NaN` |
| `no2_status` | Trạng thái đo NO2- nhằm bảo toàn ngữ nghĩa ND (measured, ND_below_LOD, not_reported) | Nominal | - | `{measured, ND_below_LOD, not_reported}` |
| `no3_mg_l` | Nồng độ ion nitrat (NO3-) quy đổi chuẩn về mg/L (NaN nếu không đo) | Continuous | mg/L | `[0.0, 500.0] hoặc NaN` |
| `o3_mg_l` | Nồng độ ozone hòa tan (O3) theo mg/L (NaN nếu không đo) | Continuous | mg/L | `[0.0, 10.0] hoặc NaN` |
| `contact_time_min` | Thời gian tiếp xúc vi sinh vật/mẫu với PAW quy đổi sang phút | Continuous | phút | `[0.10, 60.0] hoặc NaN` |
| `control_type` | Loại đối chứng sử dụng để tính log10_reduction | Nominal | - | `{water_or_pbs, water_unreported_15m, untreated_raw}` |
| `log10_reduction` | Mức giảm mật độ vi sinh vật sống tại dòng điều kiện | Continuous | log10 CFU | `[-0.50, 7.00]` |
| `censored_right` | Chỉ báo bị chặn phải ngưỡng phát hiện LOD (1 = chạm trần LOD; 0 = giá trị chính xác) | Nominal | - | `{0, 1}` |
| `event_observed` | Chỉ báo sự kiện quan sát chính xác (1 - censored_right) | Nominal | - | `{0, 1}` |
| `achieved_3log` | Chỉ báo đạt mốc diệt khuẩn thực tiễn >= 3.0 log10 CFU | Nominal | - | `{0, 1}` |
| `trace_y_source` | Truy xuất vị trí bảng/hình/trang của biến đầu ra Y (đủ 120/120 dòng) | Nominal | - | `Chuỗi trích dẫn nguồn` |
| `trace_x_source` | Truy xuất nguồn thông số hóa lý X (118/120 dòng; N/A ở 2 dòng lưu trữ ngày 1 của P01) | Nominal | - | `Chuỗi trích dẫn hoặc N/A` |
| `in_exploratory_matrix_117` | Cờ thuộc tập 117 điều kiện thăm dò ma trận nền mẫu (58 lỏng/tại chỗ vs 59 rắn off-site) | Nominal | - | `{0, 1}` |
| `in_exploratory_ph_68` | Cờ thuộc tập 68 điều kiện thăm dò độ axit pH (đã loại 4 dòng pH suy chiếu chéo bảng của P05) | Nominal | - | `{0, 1}` |
| `in_exploratory_ph_72` | Cờ thuộc tập 72 điều kiện thăm dò độ axit pH (bao gồm 4 dòng P05 Bảng 2) | Nominal | - | `{0, 1}` |
| `is_primary_representative` | Cờ đánh dấu 22 dòng đại diện chuẩn được rút lên bảng paw_study_level.csv | Nominal | - | `{0, 1}` |

### 3.7. `data/processed/p02_l9_clean_36cells.csv` ($N = 36$, $p = 13$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `cell_id` | Mã định danh 36 ô sạch sau khi loại 8 ô lỗi in da trơn của P02 | Nominal | - | `P02_C01..P02_C36` |
| `study_id` | Mã nghiên cứu gốc (P02) | Nominal | - | `{P02}` |
| `l9_run` | Số thứ tự nghiệm thức trong mảng trực giao Taguchi L9 (1..9) | Ordinal | lượt | `[1, 9]` |
| `block_id` | Chỉ số khối ghép cặp trực giao loài vi khuẩn (18 khối = 9 lượt L9 × 2 loại mô; dùng cho Clustered SE) | Ordinal | khối | `[1, 18]` |
| `tissue_pair_block` | Chỉ số khối ghép cặp nền mô Da thô vs Cơ gà (18 khối = 9 lượt L9 × 2 chủng vi khuẩn) | Ordinal | khối | `[1, 18]` |
| `temperature_c` | Nhiệt độ bể ngâm PAW (°C) | Continuous | °C | `{4.0, 25.0, 40.0}` |
| `contact_time_min` | Thời gian ngâm xử lý PAW (phút) | Continuous | phút | `{30.0, 45.0, 60.0}` |
| `thickness_mm` | Độ dày lát cắt mô gà (mm) | Continuous | mm | `{2.0, 3.0, 4.0}` |
| `bacteria_species` | Chủng vi khuẩn gây nhiễm trên mô gà | Nominal | - | `{E_coli, S_aureus}` |
| `is_ecoli` | Biến giả chủng vi khuẩn (1 = E. coli Gram âm; 0 = S. aureus Gram dương) | Nominal | - | `{0, 1}` |
| `tissue_type` | Loại bề mặt mô gà đã làm sạch | Nominal | - | `{muscle, rough_skin}` |
| `is_rough_skin` | Biến giả nền mô (1 = Da gà thô rough_skin; 0 = Mô cơ gà muscle) | Nominal | - | `{0, 1}` |
| `log10_reduction` | Mức giảm mật độ vi khuẩn sống ở nhánh PAW đơn thuần | Continuous | log10 CFU/mL | `[0.02, 0.52]` |

### 3.8. `data/processed/p05_insitu_shell_eggs_4times.csv` ($N = 4$, $p = 11$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `row_id` | Mã mốc thời gian rửa vỏ trứng tại chỗ trong P05 Bảng 2 (Lin et al., 2019) | Nominal | - | `P05_T30..P05_T120` |
| `study_id` | Mã nghiên cứu gốc (P05) | Nominal | - | `{P05}` |
| `wash_time_sec` | Thời gian phóng điện rửa vỏ trứng tại chỗ (giây) | Ordinal | giây | `{30, 60, 90, 120}` |
| `contact_time_min` | Thời gian rửa quy đổi sang phút | Continuous | phút | `{0.5, 1.0, 1.5, 2.0}` |
| `n_eggs_primary` | Cỡ mẫu mỗi nhóm theo báo cáo lặp thực nghiệm chính (n = 6 trứng/mốc) | Continuous | trứng | `{6}` |
| `n_eggs_conservative` | Cỡ mẫu kịch bản độ nhạy bảo thủ tránh gộp lặp đĩa thạch (n = 3 trứng/mốc) | Continuous | trứng | `{3}` |
| `mean_surviving_log10` | Mật độ S. Enteritidis sống sót trung bình sau xử lý PAW trên vỏ trứng | Continuous | log10 CFU/egg | `[2.17, 5.30]` |
| `sd_log10` | Độ lệch chuẩn mẫu mật độ sống sót giữa các quả trứng lặp lại | Continuous | log10 CFU/egg | `[0.12, 0.31]` |
| `mean_log10_vs_unwashed` | Mức giảm trung bình so với trứng chưa rửa ban đầu (7.68 log10 CFU/egg) | Continuous | log10 CFU/egg | `[2.38, 5.51]` |
| `log10_vs_water_60s` | Mức giảm thuần so với đối chứng rửa nước vô trùng 60 s (6.91 log10 CFU/egg) | Continuous | log10 CFU/egg | `[1.61, 4.74]` |
| `tukey_group` | Ký hiệu phân nhóm hậu kiểm Duncan/Tukey từ Bảng 2 gốc của P05 | Nominal | - | `{a, b, c}` |

### 3.9. `data/processed/p05_suspension_storage_8rows.csv` ($N = 8$, $p = 8$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `row_id` | Mã cấu hình huyền phù PAW tươi và lưu trữ 24 h trong P05 Bảng 1 | Nominal | - | `P05_S01..P05_S08` |
| `study_id` | Mã nghiên cứu gốc (P05) | Nominal | - | `{P05}` |
| `power_w` | Công suất nguồn phóng điện plasma tạo PAW (Watt) | Continuous | W | `{40, 50, 60}` |
| `activation_time_min` | Thời gian phóng điện kích hoạt nước RO ban đầu (phút) | Continuous | phút | `{10, 20, 30}` |
| `storage_hours` | Thời gian bảo quản PAW ở 4 °C trước khi diệt khuẩn (0 h = tươi; 24 h = ngày 1) | Ordinal | giờ | `{0, 24}` |
| `pH` | Độ axit của PAW tại cấu hình công suất – thời gian – bảo quản | Continuous | pH | `[2.80, 3.35]` |
| `orp_mv` | Thế oxy hóa–khử ORP của PAW đo cùng thời điểm | Continuous | mV | `[449.6, 569.6]` |
| `log10_reduction` | Mức giảm S. Enteritidis trong huyền phù so với nước vô trùng cùng ngày bảo quản | Continuous | log10 CFU/mL | `[0.36, 3.80]` |

### 3.10. `data/processed/p10_factorial_24cells.csv` ($N = 24$, $p = 9$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `cell_id` | Mã 24 ô thiết kế giai thừa cân bằng 2 đầu phun × 4 thể tích × 3 thời gian (P10 Bảng 2) | Nominal | - | `P10_F01..P10_F24` |
| `study_id` | Mã nghiên cứu gốc (P10, Lin et al., 2020) | Nominal | - | `{P10}` |
| `pair_id` | Chỉ số 12 cặp ghép theo khối (Thể tích × Thời gian) đối chiếu 2 đầu phun vs 1 đầu phun | Ordinal | cặp | `[1, 12]` |
| `num_jets` | Số lượng đầu phun plasma jet vận hành đồng thời (1 hoặc 2 đầu phun) | Ordinal | đầu phun | `{1, 2}` |
| `water_volume_ml` | Thể tích bồn nước RO xử lý rửa vỏ trứng tại chỗ (mL) | Ordinal | mL | `{250, 500, 750, 1000}` |
| `time_block` | Nhân tố chặn khối thời gian xử lý tại chỗ (30, 60, 90 giây) | Ordinal | giây | `{30, 60, 90}` |
| `contact_time_min` | Thời gian xử lý quy đổi sang phút | Continuous | phút | `{0.5, 1.0, 1.5}` |
| `air_flow_slm` | Lưu lượng dòng khí nén cấp cho đầu phun plasma (cố định 6 slm ở Bảng 2) | Continuous | slm | `{6.0}` |
| `log10_reduction` | Mức giảm S. Enteritidis thuần trên vỏ trứng so với đối chứng rửa nước vô trùng cùng mốc thời gian | Continuous | log10 CFU/egg | `[-0.05, 3.74]` |

### 3.11. `data/processed/p10_2jet_physicochem_15rows.csv` ($N = 15$, $p = 14$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `config_id` | Mã 15 cấu hình 2 đầu phun đủ bộ chỉ số hóa lý RONS (12 ô 6 slm Bảng 2 + 3 ô 10 slm Bảng 3) | Nominal | - | `P10_2J_01..P10_2J_15` |
| `study_id` | Mã nghiên cứu gốc (P10) | Nominal | - | `{P10}` |
| `num_jets` | Số đầu phun plasma (hằng số = 2 nên loại khỏi hồi quy OLS hóa lý) | Ordinal | đầu phun | `{2}` |
| `water_volume_ml` | Thể tích bồn nước RO xử lý (mL) | Continuous | mL | `{250, 500, 750, 1000}` |
| `time_block` | Thời gian phóng điện rửa vỏ trứng (giây) | Continuous | giây | `{30, 60, 90}` |
| `contact_time_min` | Thời gian tiếp xúc quy đổi sang phút (biến dự báo trực tiếp trong OLS P10) | Continuous | phút | `{0.5, 1.0, 1.5}` |
| `air_flow_slm` | Lưu lượng khí nén cấp plasma jet (6 slm hoặc 10 slm) | Continuous | slm | `{6.0, 10.0}` |
| `pH` | Độ axit của PAW ở chế độ 2 đầu phun (Bảng 4 & Bảng 5 của P10) | Continuous | pH | `[3.06, 3.40]` |
| `orp_mv` | Thế oxy hóa–khử ORP của PAW ở chế độ 2 đầu phun (Bảng 4 & Bảng 5) | Continuous | mV | `[465.2, 543.2]` |
| `h2o2_mg_l` | Nồng độ hydro peroxide H2O2 (Bảng 6 của P10) | Continuous | mg/L | `[1.65, 21.16]` |
| `o3_mg_l` | Nồng độ ozone hòa tan O3 (Bảng 6 của P10) | Continuous | mg/L | `[0.60, 1.22]` |
| `no2_mg_l` | Nồng độ ion nitrit NO2- theo dải kit HACH §2.4.4 (Bảng 7 của P10) | Continuous | mg/L | `[40.0, 55.5] hoặc [31.0, 55.5]` |
| `no3_mg_l` | Nồng độ ion nitrat NO3- (Bảng 7 của P10) | Continuous | mg/L | `[4.46, 7.26]` |
| `log10_reduction` | Mức giảm S. Enteritidis thuần so với đối chứng rửa nước vô trùng cùng thời gian | Continuous | log10 CFU/egg | `[1.49, 3.74]` |

### 3.12. `data/data_dictionary.csv` ($N = 160$, $p = 6$ cột)

| Tên biến (`column_name`) | Mô tả ý nghĩa y sinh / thống kê | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :--- | :--- | :---: | :---: | :--- |
| `dataset_file` | Đường dẫn tương đối của tệp CSV trong kho dữ liệu data/ | Nominal | - | `data/raw/*.csv, data/processed/*.csv, data/data_dictionary.csv` |
| `column_name` | Tên cột chuẩn hóa dạng snake_case khớp 100% với tệp CSV và Jupyter Notebook | Nominal | - | `Định danh cột hợp lệ` |
| `biomedical_meaning_vi` | Giải thích ý nghĩa y sinh / vi sinh / lý hóa plasma bằng tiếng Việt | Nominal | - | `Chuỗi ký tự UTF-8` |
| `data_type` | Phân loại thang đo thống kê theo chuẩn học phần (Nominal, Ordinal, Continuous) | Nominal | - | `{Nominal, Ordinal, Continuous}` |
| `unit` | Đơn vị đo lường vật lý, hóa học hoặc vi sinh chuẩn hóa | Nominal | - | `log10 CFU, pH, phút, mV, mg/L, °C, mm, mL, -` |
| `valid_range` | Miền giá trị hợp lệ hoặc tập giá trị phân loại được phép của biến | Nominal | - | `Khoảng số hoặc tập rời rạc` |

---

## 4. Quy trình Thực thi Tất định từ Đầu đến Cuối (Deterministic Execution Pipeline)

### 4.1. Sơ đồ luồng xử lý dữ liệu và tái lập kết quả
```mermaid
flowchart LR
    RAW["data/raw/*.csv<br/>(40 bài OpenAlex, P02 thô, P08 thô)"] --> NB1["notebooks/01_cleaning_and_audit.ipynb<br/>(random_seed = 42)<br/>Lọc 40->22, xóa 8 ô P02 & H2O2 P08, kiểm missingness"]
    NB1 --> PROC["data/processed/*.csv<br/>(N=22 study-level, 120 master, P02/P05/P10)"]
    PROC --> NB2["notebooks/02_eda_and_descriptive.ipynb<br/>(random_seed = 42)<br/>Bảng 2, Shapiro-Wilk, Levene, Hình 1-3"]
    NB2 --> NB3["notebooks/03_inference_and_tobit.ipynb<br/>(random_seed = 42)<br/>Welch, MW U, KW, Fisher, Log-Rank, Tobit MLE, LOSO, Nội bài"]
    NB3 --> OUT["reports/ & claims/<br/>Báo cáo DOCX/MD, Slide HUST PPTX, Claim Register"]
```

### 4.2. Chuỗi câu lệnh cài đặt và chạy lại 100% kết quả trên máy sạch (Windows PowerShell 5.1)

```powershell
# Bước 1: Nhân bản kho lưu trữ và di chuyển vào thư mục gốc dự án
git clone <URL_GITHUB_REPO> PPTK_PAW
cd PPTK_PAW

# Bước 2: Khởi tạo môi trường ảo Python 3.11 và cài đặt đầy đủ thư viện chuẩn
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# Bước 3: Thực thi tuần tự 3 Jupyter Notebook tất định (random_seed = 42) và lưu đầu ra
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/01_cleaning_and_audit.ipynb
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/02_eda_and_descriptive.ipynb
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/03_inference_and_tobit.ipynb

# Bước 4 (Tùy chọn): Tái sinh bảng tài liệu bổ trợ Excel & bộ Slide thuyết trình chuẩn HUST
.\.venv\Scripts\python.exe scripts/generate_excel.py
.\.venv\Scripts\python.exe scripts/generate_hust_paw_slides.py
```

### 4.3. Tiêu chí nghiệm thu tính tái lập (Reproducibility Verification Gates)
1. **Khớp 100% lược đồ dữ liệu (Zero Schema Drift):** Mọi tên cột trong 11 tệp CSV thuộc `data/raw/` và `data/processed/` khớp chính xác từng ký tự với `data/data_dictionary.csv` và Mục 3 của tài liệu này.
2. **Thực thi sạch từ trên xuống dưới (Top-to-Bottom Clean Execution):** Cả ba notebook `01` $\rightarrow$ `02` $\rightarrow$ `03` chạy thông suốt từ kernel mới (`Restart & Run All`) không phát sinh ngoại lệ (*zero errors*), không yêu cầu kết nối mạng Internet sau khi tải kho.
3. **Khớp số liệu thống kê tới từng chữ số thập phân:** Mọi tham số trọng yếu (tập $N=20$: $3,828\text{ vs }1,514$, Welch $p = 0,0017$, MW $p = 0,0049$, $d = 1,78$; Fisher $N=22$: $10/11\text{ vs }2/11$, $p = 0,0019$; Log-Rank $p = 0,0001$; Tobit MLE $N=16$: $\text{LR }\chi^2 = 11,01$, $p = 0,0117$, $\beta_{\text{rắn}} = -1,998$, $p = 0,0032$, LOSO $[-2,331;\ -1,787]$; OLS $N=14$: $\beta_{\text{rắn}} = -1,720$, $p = 0,0485$; `P02` $R^2 = 0,908$; `P05` $F = 244,61$; `P10` $F = 27,78$ & $R^2 = 0,846$) đều được tái sinh nhất quán giữa mã nguồn, Báo cáo cuối kỳ, Slide HUST và Sổ đăng ký tuyên bố (`claims/CLAIM_REGISTER.md`).
