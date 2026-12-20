# Đánh giá Định lượng Hiệu quả Khử khuẩn của Nước Hoạt hóa Plasma (PAW) trên Thực phẩm Rắn so với Môi trường Lỏng: Phân tích Thứ cấp & Hồi quy Kiểm duyệt từ 22 Nghiên cứu Độc lập

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![License: Open Science](https://img.shields.io/badge/Data-Open%20Access%20(OpenAlex%202016--2026)-brightgreen.svg)](docs/02_DATA_AUDIT_TEMPLATE.md)
[![Reproducibility](https://img.shields.io/badge/Seed-random__seed%20%3D%2042-orange.svg)](docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md)
[![Release](https://img.shields.io/badge/Release-v1.0.0-red.svg)](releases/v1.0.0_RELEASE_NOTES.md)

**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*)  
**Đơn vị:** Đại học Bách khoa Hà Nội (HUST) — Năm học 2026  
**Nhóm sinh viên thực hiện:**
- **Phạm Trường Giang** — MSSV: `202414495`
- **Nguyễn Tiến Lộc** — MSSV: `202414537`

**Giảng viên hướng dẫn:** TS. Trần Anh Vũ

---

## 1. Mục tiêu Dự án (Objectives)

Nước hoạt hóa plasma (**Plasma-Activated Water — PAW**) được kỳ vọng là công nghệ khử khuẩn phi nhiệt thân thiện môi trường thay thế nước clo truyền thống nhờ hỗn hợp các gốc oxy và nitơ hoạt tính (**RONS**: $\text{H}_2\text{O}_2$, $\text{O}_3$, $\text{NO}_2^-$, $\text{NO}_3^-$, $\text{ONOOH}$) tự phân rã sau xử lý. Tuy nhiên, hiệu quả khử khuẩn công bố trong y văn dao động cực mạnh từ gần $0$ đến trên $6,0\ \log_{10}\ \text{CFU}$, tạo ra nghịch lý lớn giữa thử nghiệm ống nghiệm và thực tế bảo quản thực phẩm.

Dự án này xây dựng một **hệ điều hành nghiên cứu khoa học mở, tái lập 100%** trên 22 nghiên cứu thực nghiệm độc lập (2016–2026) để giải quyết **3 mục tiêu nghiên cứu cốt lõi**:

1. **Mục tiêu 1 — Lượng hóa chênh lệch theo tầng nền mẫu và chế độ xử lý ($H_1$):** So sánh mức giảm mật độ vi sinh ($\log_{10}\ \text{CFU}$) và tỷ lệ đạt mốc khử nhiễm thực tiễn $\ge 3,0\ \log_{10}$ ($\ge 99,9\%$) giữa nhóm **Huyền phù lỏng / Rửa tại chỗ (*in-situ*)** và nhóm **Thực phẩm rắn xử lý bằng PAW tạo sẵn (*off-site*)**, kể cả khi bảo toàn các nghiên cứu đạt trần giới hạn phát hiện (**LOD**).
2. **Mục tiêu 2 — Kiểm soát đồng thời độ axit (pH) và thời gian tiếp xúc ($H_2$):** Xác định tác động độc lập của nền thực phẩm rắn sau khi hiệu chỉnh đồng thời pH và thời gian tiếp xúc bằng mô hình **Gaussian Tobit MLE bị chặn phải ($N = 16$)**, đối chiếu trực tiếp thiên kiến cắt cụt với **OLS ($N = 14$)** và kiểm định độ bền **Leave-One-Study-Out (LOSO)** 16 vòng.
3. **Mục tiêu 3 — Giải mã cơ chế vận hành và cấu trúc mô nội bài ($H_3$):** Phân tích thiết kế yếu tố đầy đủ bên trong các nghiên cứu điển hình (`P02` thịt gà $L_9$, `P05` vỏ trứng theo thời gian & lưu trữ, `P10` tương tác số đầu phun $\times$ thể tích nước và hồi quy hóa lý RONS).

### Kết quả Định lượng Trọng tâm
- **So sánh 2 nhóm ($N = 20$ không bị chặn):** Huyền phù/Tại chỗ đạt **$3,828 \pm 1,501\ \log_{10}$** cao hơn **$2,313\ \log_{10}$** so với Thực phẩm rắn tạo sẵn (**$1,514 \pm 1,111\ \log_{10}$**; Welch $t = 3,842, p = 0,0017$; Mann–Whitney $p = 0,0049$; Cohen's $d = 1,78$).
- **Bảo toàn 2 bài chạm trần LOD ($N = 22$):** Log-Rank $\chi^2 = 14,90$ ($p = 0,0001$); Peto–Prentice $p = 0,0014$; tỷ lệ đạt mốc $\ge 3,0\ \log_{10}$ chênh **90,9% (10/11)** vs **18,2% (2/11)** (Fisher $p = 0,0019$, Cramér's $V = 0,730$).
- **Hồi quy đa biến Gaussian Tobit MLE ($N = 16$):** $\text{LR }\chi^2(3) = 11,01$ ($p = 0,0117$); nền Thực phẩm rắn tạo sẵn vẫn làm giảm **$-1,9984\ \log_{10}$** ($p = 0,0032$), bền vững qua toàn bộ 16 vòng LOSO ($[-2,331;\ -1,787]$, mọi $p \le 0,0148$).

---

## 2. Mô tả Dữ liệu & Bản quyền Cấp phép (Dataset Description & Licensing)

- **Nguồn gốc dữ liệu:** Truy xuất có hệ thống từ cơ sở dữ liệu học thuật mở **OpenAlex (2016–2026)** qua 2 đợt (26 bài PAW tổng quát + 14 bài thực phẩm rắn có mục tiêu = **40 bài PDF Open Access toàn văn**). Sau kiểm toán 4 tiêu chí bắt buộc: loại 15 bài `DROP`, giữ 3 bài nền tham khảo (`P03`, `P13`, `P23`), thu được **22 nghiên cứu thực nghiệm độc lập sạch (`[1]`–`[22]`, mã `P01`–`P38`)** tương ứng **120 dòng điều kiện PAW đơn thuần**.
- **Tính cân bằng & biến số chính:**
  - Cân bằng tự nhiên **11 Huyền phù lỏng / Rửa tại chỗ** (9 huyền phù — trong đó 2 bài chạm trần LOD là `P15` $\ge 4,0$ và `P21` $> 6,0$ — cùng 2 bài vỏ trứng *in-situ* `P05`, `P10`) vs **11 Thực phẩm rắn tạo sẵn** (3 mô động vật giàu đạm, 6 nông sản hệ vi sinh tự nhiên, 2 nông sản trơn gây nhiễm nhân tạo).
  - Các biến chính: `log10_reduction` ($\log_{10}\ \text{CFU}$), `censored_right` / `event_observed`, `achieved_3log`, `matrix_group`, `is_solid_offsite`, `stratum`, `pH`, `contact_time_min`, `control_type`, cùng các biến hóa lý nội bài (`orp_mv`, `h2o2_mg_l`, `o3_mg_l`, `no2_mg_l`, `no3_mg_l`, `num_jets`, `water_volume_ml`).
- **Danh mục tệp dữ liệu chuẩn hóa (`data/`):**
  - *Dữ liệu thô kiểm toán (`data/raw/`):* `paw_openalex_screening_40.csv` ($40 \times 9$), `paw_supplementary_agronomy_11.csv` ($11 \times 10$), `p02_l9_raw_44cells.csv` ($44 \times 11$), `p08_raw_conditions.csv` ($6 \times 10$).
  - *Dữ liệu đã làm sạch (`data/processed/`):* `paw_study_level.csv` ($22 \times 27$), `paw_master_dataset.csv` ($120 \times 32$), `p02_l9_clean_36cells.csv` ($36 \times 13$), `p05_insitu_shell_eggs_4times.csv` ($4 \times 11$), `p05_suspension_storage_8rows.csv` ($8 \times 8$), `p10_factorial_24cells.csv` ($24 \times 9$), `p10_2jet_physicochem_15rows.csv` ($15 \times 14$).
  - *Từ điển dữ liệu (khớp 100% tên cột):* [`data/DATA_DICTIONARY.md`](data/DATA_DICTIONARY.md) & [`data/data_dictionary.csv`](data/data_dictionary.csv).
- **Cấp phép & An toàn thông tin (Licensing & Privacy):**
  - 100% bài báo nguồn là ấn phẩm **Open Access** (chủ yếu giấy phép **CC-BY 4.0** của Nature Portfolio, MDPI, Frontiers, Springer Open); mọi trích dẫn DOI đều được kiểm chứng thủ công 100%.
  - Toàn bộ dữ liệu là kết quả thực nghiệm vi sinh *in vitro* / trên thực phẩm, **không chứa bất kỳ dữ liệu bệnh nhân hay thông tin định danh cá nhân (Zero PII/PHI)**.

---

## 3. Quy trình Làm việc & Kiến trúc Kho lưu trữ 7 Thư mục (Workflow & Architecture)

### 3.1. Sơ đồ Quy trình Phân tích Hai Tầng

```mermaid
flowchart LR
    A["OpenAlex OA Search<br/>(40 PDFs, 2 Waves)"] --> B["Screening & Audit<br/>(01_cleaning_and_audit.ipynb)"]
    B --> C["Clean Datasets<br/>22 Studies / 120 Conditions<br/>(Zero Pseudoreplication)"]
    C --> D["EDA & Assumptions<br/>(02_eda_and_descriptive.ipynb)<br/>Shapiro-Wilk, Levene"]
    D --> E["Tier 1: Study-Level<br/>Welch, MW U, KW, Fisher<br/>KM / Log-Rank / Tobit MLE N=16<br/>+ 16-Round LOSO & Table A1"]
    D --> F["Tier 2: Within-Study<br/>P02 L9 Paired & OLS<br/>P05 ANOVA & ORP<br/>P10 2-Way ANOVA & RONS OLS"]
    E --> G["Claim Register (C01-C18)<br/>Final Report, HUST Slides<br/>& Educational Case Study"]
    F --> G
```

### 3.2. Cấu trúc 7 Thư mục Chuẩn Khoa học Mở

```text
PPTK_PAW/
├── README.md                                  # Tài liệu tổng quan 5 mục chuẩn (tệp này)
├── requirements.txt                           # Danh sách thư viện Python cố định phiên bản
├── .gitignore                                 # Quy tắc loại trừ .venv, cache, scratch files
├── docs/                                      # Sổ tay + 8 biểu mẫu thiết kế + Khai báo AI
│   ├── 00_SO_TAY_HUONG_DAN_DU_AN.md
│   ├── 01_CLINICAL_QUESTION_TEMPLATE.md
│   ├── 02_DATA_AUDIT_TEMPLATE.md
│   ├── 03_LITERATURE_REVIEW_TEMPLATE.md
│   ├── 04_REPRODUCIBILITY_PLAN_TEMPLATE.md
│   ├── 05_STATISTICAL_ANALYSIS_PLAN.md
│   ├── 06_MODEL_EVALUATION_TEMPLATE.md
│   ├── 07_ETHICAL_REVIEW_TEMPLATE.md
│   ├── 08_PROJECT_REFLECTION_TEMPLATE.md
│   └── AI_USAGE_DECLARATION.md
├── data/                                      # Dữ liệu thô, dữ liệu sạch & Từ điển dữ liệu
│   ├── DATA_DICTIONARY.md
│   ├── data_dictionary.csv
│   ├── raw/                                   # 4 tệp CSV kiểm toán nguồn gốc
│   └── processed/                             # 7 tệp CSV sạch đầu vào cho notebooks
├── notebooks/                                 # 3 Jupyter Notebook thực thi tuần tự (seed=42)
│   ├── 01_cleaning_and_audit.ipynb
│   ├── 02_eda_and_descriptive.ipynb
│   └── 03_inference_and_tobit.ipynb
├── prompts/                                   # Lịch sử Prompt AI & Nhật ký kiểm chứng
│   ├── README.md
│   ├── 01_literature_screening_prompts.md
│   ├── 02_data_audit_and_tobit_prompts.md
│   └── 03_visualization_and_reporting_prompts.md
├── claims/                                    # Sổ đăng ký tuyên bố khoa học (C01..C18)
│   ├── CLAIM_REGISTER.md
│   └── claim_register.csv
├── reports/                                   # Sản phẩm cuối kỳ (IEEE/HUST), Slide, Poster & Case Study
│   ├── Bao_Cao_IEEE_PAW_HUST.docx             # Báo cáo chính thức chuẩn hội nghị IEEE 2 cột (A4)
│   ├── Bao_Cao_IEEE_PAW_HUST.pdf              # Bản xuất PDF 5 trang từ Microsoft Word
│   ├── Suon_Bao_Cao_IEEE_PAW_HUST.docx        # Sườn dàn ý báo cáo chuẩn IEEE 2 cột
│   ├── Bao_Cao_Cuoi_Ky_PAW_HUST.docx
│   ├── Bao_Cao_Cuoi_Ky_PAW_HUST.md
│   ├── Bao_Cao_Thong_Ke_PAW_HUST.pptx
│   ├── CASE_STUDY_PAW_CENSORED_BIOSTATISTICS.md
│   ├── Poster_PAW_HUST_*.png                  # Các phiên bản Poster học thuật HUST
│   ├── figures/                               # 5 đồ thị 300 DPI + thư mục ieee_cropped/ (4 hình đơn cột)
│   └── supplementary/                         # Bảng 11 tài liệu nền & Lịch trình 12 tuần
├── releases/                                  # Hồ sơ phát hành chính thức v1.0.0
│   ├── v1.0.0_RELEASE_NOTES.md
│   └── SUBMISSION_CHECKLIST_VERIFIED.md
└── scripts/                                   # Tiện ích tự động hóa Báo cáo IEEE, Slide HUST & Excel
```

---

## 4. Hướng dẫn Cài đặt & Thực thi Tái lập (Setup & Execution Instructions)

### 4.1. Yêu cầu Môi trường
- **Hệ điều hành:** Windows 10/11 (PowerShell 5.1+), macOS hoặc Linux.
- **Phiên bản Python:** **Python 3.11** (môi trường ảo `.venv`).
- **Hạt giống ngẫu nhiên cố định:** `random_seed = 42` được khóa ở đầu mọi notebook để đảm bảo kết quả bootstrap và hoán vị Peto–Prentice lặp lại chính xác 100%.

### 4.2. Cài đặt Môi trường Ảo (Windows PowerShell)

```powershell
# 1. Di chuyển vào thư mục gốc dự án
cd PPTK_PAW

# 2. Tạo và kích hoạt môi trường ảo Python 3.11
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Cài đặt toàn bộ thư viện cố định từ requirements.txt
pip install --upgrade pip
pip install -r requirements.txt
```

### 4.3. Thực thi Tuần tự Toàn bộ Pipeline Phân tích

Chạy lần lượt 3 Jupyter Notebook theo đúng thứ tự từ `01` đến `03` (mỗi notebook tự động kiểm chứng dữ liệu đầu vào từ `data/` và lưu toàn bộ kết quả thực thi):

```powershell
# Bước 1: Kiểm toán sàng lọc 40 -> 22 bài, làm sạch P02/P08, cờ kiểm duyệt LOD & missingness
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/01_cleaning_and_audit.ipynb

# Bước 2: Thống kê mô tả (Bảng 2), kiểm định Shapiro-Wilk, Levene và trực quan hóa EDA
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/02_eda_and_descriptive.ipynb

# Bước 3: Kiểm định 2 nhóm, Kruskal-Wallis, Fisher, Kaplan-Meier/Log-Rank, Gaussian Tobit MLE (N=16) vs OLS (N=14), LOSO 16 vòng, Bảng A1 và phân tích nội bài P02/P05/P10
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace notebooks/03_inference_and_tobit.ipynb
```

Hoặc mở giao diện tương tác để xem từng cell:
```powershell
.\.venv\Scripts\python.exe -m jupyter notebook notebooks/
```

---

## 5. Giới hạn của Nghiên cứu (Limitations)

Nhằm đảm bảo diễn giải khoa học thận trọng và tránh ngoại suy quá mức, nghiên cứu công bố tường minh **4 giới hạn chính**:

1. **Đồng biến giữa nền thực phẩm rắn và chế độ PAW tạo sẵn (*Matrix–Mode Collinearity*):** Trong kho dữ liệu quan sát $N = 22$, toàn bộ 11 nghiên cứu thực phẩm rắn đều dùng PAW tạo sẵn (*off-site*), trong khi 2 nghiên cứu rửa tại chỗ (*in-situ*) đều thực hiện trên vỏ trứng trơn (`P05`, `P10`). Do đó, phân tích chưa thể tách rời hoàn toàn đóng góp nhân quả thuần của nền hữu cơ và chế độ phát sinh gốc ngắn hạn nếu chưa có thêm thực nghiệm phóng điện *in-situ* trực tiếp trên thịt/cá/rau củ.
2. **Đa dạng loại đối chứng nền (*Control Heterogeneity*):** Một số bài báo gốc tính mức giảm so với mẫu ban đầu chưa rửa, trong khi nhóm còn lại trừ đi hiệu ứng rửa cơ học của nước vô trùng/PBS. Phân tích độ nhạy chỉ giữ nhóm đối chứng nước/PBS (`7v6` và `7v5`, Bảng A1) vẫn xác nhận khác biệt liên tục có ý nghĩa theo Welch's $t$ ($p = 0,0444$ và $0,0292$), song cỡ mẫu con nhỏ làm giảm lực kiểm định của bảng chéo Fisher.
3. **Khuyết thiếu thông số hóa lý RONS trên nhóm thực phẩm rắn:** Đa số công bố trên thịt, thủy sản và rau củ chỉ báo cáo pH và thời gian ngâm mà thiếu nồng độ định lượng đồng bộ của $\text{H}_2\text{O}_2$, $\text{NO}_2^-$, $\text{NO}_3^-$ và $\text{O}_3$; vì vậy mô hình hóa lý chi tiết RONS hiện chỉ thực hiện được ở cấp nội bài (`P10`, $k = 15$).
4. **Hiện diện của 1 bản thảo tiền công bố & phạm vi khái quát loài vi khuẩn:** Kho dữ liệu có 1 công trình khởi nguồn từ bản thảo preprint (`P04`, Wang et al., 2024 — đã xuất bản chính thức trên *Water Research*), nhưng kịch bản độ nhạy loại `P04` ($N = 19$) giữ nguyên mọi kết luận. Ngoài ra, phát hiện về độ nhạy cảm giữa vi khuẩn Gram âm (*E. coli*) và Gram dương (*S. aureus*) chỉ giới hạn trong thiết kế nội bài thịt gà `P02`, không nên khái quát hóa cơ học cho mọi chủng vi sinh vật.
