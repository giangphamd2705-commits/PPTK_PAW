# Hiệu quả khử khuẩn của nước hoạt hóa plasma trên thực phẩm rắn và môi trường lỏng: Phân tích thống kê thứ cấp 22 nghiên cứu thực nghiệm

## Tóm tắt

Nước hoạt hóa plasma (PAW) khử khuẩn mạnh trong ống nghiệm, nhưng hiệu lực trên thực phẩm rắn biến động lớn và thường thấp hơn nhiều. Báo cáo thực hiện phân tích thứ cấp trên 22 nghiên cứu độc lập (sàng lọc từ 40 công bố OpenAlex giai đoạn 2016–2026) nhằm so sánh mức giảm mật độ vi sinh giữa nhóm huyền phù lỏng hoặc rửa tại chỗ (*n* = 11) và nhóm thực phẩm rắn dùng PAW tạo sẵn (*n* = 11). Mỗi nghiên cứu đóng góp đúng một quan sát đại diện để tránh lặp giả. Các phương pháp gồm kiểm định Welch, Mann–Whitney *U*, Fisher chính xác, Log-Rank và hồi quy đa biến (Tobit hợp lý cực đại bảo toàn dữ liệu bị chặn giới hạn phát hiện đối chiếu OLS-HC3) hiệu chỉnh pH và thời gian tiếp xúc. Trên 20 bài không bị chặn, nhóm lỏng/tại chỗ đạt 3.83 ± 1.50 log₁₀ CFU, cao hơn nhóm thực phẩm rắn (1.51 ± 1.11 log₁₀ CFU) một lượng +2.31 log₁₀ CFU (KTC 95% [1.03, 3.60], Cohen's *d* = 1.78, *p* = 0.0017). Trên cả 22 bài, tỷ lệ đạt ngưỡng ≥ 3.0 log₁₀ (diệt ≥ 99.9%) là 90.9% so với 18.2% (chênh +72.7%, KTC 95% [31.6, 87.8], Cramér's *V* = 0.73, *p* = 0.0019). Sau khi giữ cố định pH và thời gian tiếp xúc, hiệu lực trên thực phẩm rắn vẫn hụt −2.00 log₁₀ CFU (KTC 95% [−3.33, −0.67], *p* = 0.0032), dù sai số dự báo ngoài mẫu cho nghiên cứu mới còn cao (*R*² ngoài mẫu âm). Kết quả cho thấy không thể ngoại suy trực tiếp hiệu lực từ ống nghiệm sang thực phẩm rắn và cần kiểm nghiệm vi sinh trực tiếp trước khi ứng dụng.

## Đặt vấn đề

Kiểm soát các mầm bệnh truyền qua thực phẩm như *Escherichia coli*, *Salmonella* spp. và *Staphylococcus aureus* trên thịt, thủy sản, trứng vỏ và rau ăn sống thường phụ thuộc vào nước clo, vốn dễ tạo phụ phẩm khử trùng gốc halogen. Nước hoạt hóa plasma (PAW) tạo ra khi phóng điện plasma lạnh áp suất khí quyển tiếp xúc nước sạch, hạ pH xuống 2.0–3.5 và sinh hỗn hợp các gốc oxy, nitơ hoạt tính (RONS) gồm H₂O₂, O₃, NO₂⁻, NO₃⁻ và ONOOH [1]. Các gốc này phá hủy màng tế bào vi khuẩn và tự phân rã mà không để lại dư lượng clo. Với mật độ vi sinh ban đầu 10⁵–10⁷ đơn vị hình thành khuẩn lạc (CFU), mức giảm 1.0, 2.0 và ≥ 3.0 log₁₀ CFU lần lượt tương ứng diệt 90%, 99% và ≥ 99.9% vi khuẩn (ngưỡng khử nhiễm thực hành).

Tuy vậy, dữ liệu giai đoạn 2016–2026 cho thấy khoảng cách lớn giữa ống nghiệm và thực phẩm rắn. Trên thịt gà ngâm PAW tạo sẵn trong [2], mức giảm trung bình chỉ dưới 0.25 log₁₀ CFU/g, trong khi huyền phù lỏng ở [1], [3] hoặc rửa vỏ trứng ngay tại buồng phóng điện ở [4] đạt 3.0 đến trên 6.0 log₁₀; lá rau bina trong [5] cũng chỉ giảm 1.00 log₁₀. Tổng hợp số liệu thứ cấp cho bài toán này dễ vướng ba sai lệch thống kê: (1) lặp giả (*pseudoreplication*) khi gộp hàng chục dòng thí nghiệm của cùng một bài như quan sát độc lập; (2) dữ liệu bị chặn phải tại giới hạn phát hiện (LOD) khi khuẩn lạc giảm dưới ngưỡng đếm đĩa thạch; và (3) nhiễu do khác biệt pH cùng thời gian tiếp xúc giữa các bài.

Theo khung PECO, câu hỏi đặt ra là: trên các hệ thử nghiệm PAW vật lý đơn thuần (P), xử lý thực phẩm rắn bằng PAW tạo sẵn (E) có làm giảm mức hạ mật độ vi sinh và tỷ lệ đạt mốc ≥ 3.0 log₁₀ (O) so với huyền phù lỏng hoặc rửa tại chỗ (C) hay không? Cặp giả thuyết hai phía ở mức α = 0.05 kiểm định *H*₀ (không có khác biệt hiệu lực giữa hai nhóm; hệ số nền rắn bằng 0 sau khi hiệu chỉnh pH, thời gian) với *H*ₐ (tồn tại chênh lệch hiệu lực). Ba mục tiêu gồm: (1) lượng hóa chênh lệch mức giảm log₁₀ CFU và tỷ lệ đạt ≥ 3.0 log₁₀ giữa hai nhóm; (2) ước lượng tác động độc lập của nền thực phẩm rắn qua hồi quy đa biến có bảo toàn dữ liệu bị chặn LOD; và (3) đánh giá sai số dự báo ngoài mẫu cùng rủi ro an toàn thực phẩm.

## Phương pháp

### Sàng lọc dữ liệu FAIR và khử lặp giả

Từ 40 bài báo toàn văn Open Access trên OpenAlex (2016–2026; 26 bài đợt 1 tổng quát, 14 bài đợt 2 tập trung thực phẩm rắn), kiểm toán PDF theo 4 tiêu chí (PAW vật lý, số liệu log₁₀ CFU hoặc phần trăm giảm quy đổi được, tách riêng nhánh PAW đơn thuần, nhất quán đơn vị) đã loại 15 bài phối hợp tác nhân khác hoặc thiếu bảng CFU và tách 3 bài nền. Kho dữ liệu sạch gồm 22 nghiên cứu độc lập [1]–[22] (120 dòng điều kiện PAW đơn thuần) gắn mã DOI theo nguyên tắc FAIR, sau khi đã lọc bỏ 8 ô da gà trơn in lặp trong [2] và 1 dòng H₂O₂ pha hóa chất mô phỏng trong [6].

Do số dòng không đều ([2] có 36 dòng, [7] có 27 dòng), phân tích cấp nghiên cứu chỉ lấy đúng 1 quan sát đại diện chuẩn cho mỗi bài (ưu tiên PAW mới tạo, đối chứng nước sạch/PBS và cấu hình trung tâm của tác giả gốc). Hai nhóm cân bằng 11 so với 11: Nhóm 1 gồm 9 bài huyền phù lỏng ([1], [3], [6], [8]–[12], [14]) và 2 bài rửa vỏ trứng tại chỗ ([4], [7]); Nhóm 2 gồm 11 bài thực phẩm rắn dùng PAW tạo sẵn trên đạm động vật ([2], [19], [20]), nông sản mang vi sinh tự nhiên ([5], [13], [15], [17], [21], [22]) và nông sản trơn gây nhiễm nhân tạo ([16], [18]).

### Biến số, giới hạn phát hiện và kế hoạch phân tích (SAP)

Biến kết cục liên tục tính theo *Y* = log₁₀(*N*₀ / *N*ₜ) (hoặc *Y* = −log₁₀(1 − *P*/100) khi *P* < 100%), đi kèm biến nhị phân đạt chuẩn *Y* ≥ 3.0 log₁₀. Hai nghiên cứu Nhóm 1 vượt trần đếm khuẩn lạc (≥ 4.0 log₁₀ ở [10] và > 6.0 log₁₀ ở [12]) được bảo toàn dưới dạng cận dưới kèm cờ kiểm duyệt phải thay vì xóa bỏ hay gán bằng 0. Độ pH khuyết ở 6/22 bài (27.3%: [3], [11] ở Nhóm 1 và [2], [13], [19], [20] gồm cả 3/3 bài thịt, cá, tôm ở Nhóm 2; Fisher *p* = 0.64); riêng [4] dùng pH 3.13 chuyển bảng và được kiểm tra độ nhạy loại trừ. Tập hồi quy đa biến gồm *N* = 16 bài đủ cả pH và thời gian tiếp xúc.

Phân tích chạy trên Python 3.11 (`random_seed = 42`, α = 0.05 hai phía). Sau kiểm định chuẩn Shapiro–Wilk và đồng nhất phương sai Levene, hai nhóm được so sánh bằng Welch's *t*-test (kèm Cohen's *d*, lực kiểm định) và Mann–Whitney *U* trên *N* = 20 bài không bị chặn; kiểm định Fisher chính xác, Log-Rank và Tobit 2 nhóm thực hiện trên toàn bộ *N* = 22 bài. Mô hình đa biến *Y*ᵢ = β₀ + β₁pHᵢ + β₂*T*ᵢ + β₃*S*ᵢ + εᵢ (*S* = 1 cho thực phẩm rắn tạo sẵn, *T* theo phút) được ước lượng bằng Tobit hợp lý cực đại (Tobit MLE, *N* = 16) đối chiếu OLS-HC3 (*N* = 14, kiểm tra VIF, Shapiro–Wilk, Breusch–Pagan). Độ vững kiểm tra qua loại *Aspergillus flavus* [14], loại [4], loại preprint [3], đổi đại diện 4–6 bài, tách đối chứng nước/PBS và rút từng bài (LOSO). Khả năng dự báo ngoài mẫu đánh giá bằng kiểm định chéo bỏ từng bài (LOOCV) qua RMSE, *R*² ngoài mẫu, AUROC, điểm Brier và lỗi phân loại tại ngưỡng 0.50.

## Kết quả

### Phân bố dữ liệu và so sánh hiệu lực hai nhóm

Trên 20 bài không bị chặn LOD, mức giảm chung đạt 2.56 ± 1.73 log₁₀ CFU (trung vị 2.75, IQR 2.50, biên độ −0.01 đến 6.00 log₁₀), không vi phạm phân phối chuẩn (Shapiro–Wilk *p* = 0.40) và đồng nhất phương sai (Levene *p* = 0.56). Trên Hình 1, 9/11 bài thực phẩm rắn nằm dưới ngưỡng 3.0 log₁₀; cả 3 bài thịt gà [2] (0.18), cá chép [19] (−0.01) và tôm thẻ [20] (2.49 log₁₀) đều dưới 2.5 log₁₀.

![Hình 1. Mức giảm mật độ vi sinh trên 22 nghiên cứu độc lập](figures/ieee_cropped/fig1_phan_bo_22.png)

Trên *N* = 20 (Bảng 1, Hình 2), nhóm lỏng/tại chỗ đạt 3.83 ± 1.50 log₁₀ CFU, cao hơn nhóm thực phẩm rắn (1.51 ± 1.11 log₁₀) một lượng +2.31 log₁₀ (KTC 95% [1.03, 3.60], Welch *t* = 3.84, *p* = 0.0017, Cohen's *d* = 1.78, lực kiểm định 94.7%). Mann–Whitney *U* cho kết quả tương đồng về trung vị (3.70 so với 1.26 log₁₀, Δ = +2.44, *r* = 0.76, *p* = 0.0049). Khi giữ đủ 2 bài LOD trên *N* = 22, chênh lệch càng rõ qua Log-Rank (χ² = 14.90, *p* = 0.0001) và Tobit 2 nhóm (β = −2.69 log₁₀, *p* < 0.0001). Về tỷ lệ đạt ≥ 3.0 log₁₀ trên *N* = 22 (Hình 3), nhóm lỏng/tại chỗ đạt 90.9% (10/11) so với 18.2% (2/11) ở nhóm rắn, chênh +72.7 điểm phần trăm (KTC 95% [31.6, 87.8], OR = 45.0, Cramér's *V* = 0.73, Fisher *p* = 0.0019, lực kiểm định 93.6%). Hai bài thực phẩm rắn duy nhất đạt chuẩn đều là nông sản trơn gây nhiễm nhân tạo rửa ở pH ≤ 2.8 trong 10–15 phút: dâu tây [16] (3.13) và xà lách [18] (3.46 log₁₀).

**Bảng 1.** Thống kê mô tả và so sánh hiệu quả khử khuẩn giữa hai nhóm.

| Chỉ số đánh giá | Lỏng / Tại chỗ | Thực phẩm rắn | Chênh lệch [KTC 95%], Cỡ hiệu ứng & *p* |
|---|---:|---:|---|
| Cỡ mẫu toàn bộ (chặn LOD) | *n* = 11 (2 bài) | *n* = 11 (0 bài) | *N* = 22 nghiên cứu độc lập |
| Trung bình ± SD (*N* = 20) | 3.83 ± 1.50 | 1.51 ± 1.11 | +2.31 [1.03, 3.60]; *d* = 1.78; *p* = 0.0017 |
| Trung vị (IQR) (*N* = 20) | 3.70 (1.78) | 1.26 (1.13) | Δ = +2.44; *r* = 0.76; MW *p* = 0.0049 |
| Tỷ lệ đạt ≥ 3.0 log₁₀ (*N* = 22) | 10/11 (90.9%) | 2/11 (18.2%) | +72.7% [31.6, 87.8]; *V* = 0.73; *p* = 0.0019 |

![Hình 2. Phân bố mức giảm mật độ vi sinh ở cấp nghiên cứu không bị chặn](figures/ieee_cropped/fig2_boxplot_n20.png)

![Hình 3. Tỷ lệ nghiên cứu đạt ngưỡng khử nhiễm >= 3.0 log10 CFU](figures/ieee_cropped/fig3_ty_le_3log_n22.png)

### Hồi quy đa biến, độ vững và sai số dự báo ngoài mẫu

Trên *N* = 16 bài đủ biến (Bảng 2, Hình 4), mô hình Tobit MLE có ý nghĩa tổng thể (LR χ²(3) = 11.01, *p* = 0.0117, σ = 1.25). Giữ cố định pH và thời gian tiếp xúc, nền thực phẩm rắn vẫn giảm β₃ = −2.00 log₁₀ (KTC 95% [−3.33, −0.67], Wald *p* = 0.0032, lực kiểm định 83.8%). Khi bỏ 2 bài LOD để chạy OLS-HC3 (*N* = 14; VIF ≤ 1.12, Shapiro *p* = 0.47, Breusch–Pagan *p* = 0.75), hệ số nền rắn bị nén về −1.72 log₁₀ (KTC 95% [−3.43, −0.01], *p* = 0.0407) và lực kiểm định sụt xuống 52.8% do thiên kiến cắt cụt. Hệ số pH (−0.56, *p* = 0.3762) và thời gian (+0.027/phút, *p* = 0.1534) đúng dấu lý thuyết nhưng KTC 95% rộng ở *N* = 16; tuy nhiên phân tích nội bài khẳng định tác động vận hành rõ rệt: *E. coli* giảm cao hơn *S. aureus* ở 18/18 cặp mô gà trong [2] (+0.071 log₁₀, KTC 95% [0.051, 0.091], *p* = 0.0002, OLS 5 biến *R*² = 0.908), thời gian rửa trứng 30–120 giây tăng mạnh mức diệt khuẩn trong [4] (ANOVA *p* < 0.0001), và cấu hình 2 đầu phun khắc phục sụt giảm hiệu lực do pha loãng thể tích ở 1000 mL trong [7] (tương tác *p* < 0.0001, η²ₚ = 0.856).

**Bảng 2.** Kết quả hồi quy đa biến mức giảm vi sinh cấp nghiên cứu.

| Biến giải thích | Tobit β [KTC 95%] (*N* = 16) | Tobit *p* | OLS-HC3 β [KTC 95%] (*p*) (*N* = 14) |
|---|---:|---:|---:|
| Hệ số chặn (Intercept) | 5.04 [1.21, 8.88] | 0.0100 | 4.53 [−0.23, 9.29] (0.0595) |
| Độ pH của PAW | −0.56 [−1.79, 0.67] | 0.3762 | −0.39 [−2.01, 1.23] (0.6072) |
| Thời gian tiếp xúc (phút) | 0.03 [−0.01, 0.06] | 0.1534 | 0.01 [−0.05, 0.06] (0.8438) |
| Thực phẩm rắn (PAW tạo sẵn) | −2.00 [−3.33, −0.67] | 0.0032 | −1.72 [−3.43, −0.01] (0.0407) |

![Hình 4. Mô hình hồi quy Tobit đa biến mức giảm log10 CFU theo độ pH tại mốc 10 phút](figures/ieee_cropped/fig4_tobit_n16.png)

Kết luận bền vững khi loại bào tử nấm *A. flavus* [14] (Welch +2.39 log₁₀, *p* = 0.0033; Tobit β₃ = −2.08, *p* = 0.00075), loại [4] (*N* = 15, β₃ = −1.95, *p* = 0.0081), loại preprint [3] (Welch *p* = 0.0037), đổi đại diện 4–6 bài (*p* ≤ 0.0046), tách đối chứng nước/PBS (*p* = 0.029–0.044) và qua cả 16 vòng LOSO (β₃ ∈ [−2.33, −1.79], mọi *p* ≤ 0.0148). Ngược lại, kiểm định chéo LOOCV cho thấy sai số dự báo ngoài mẫu còn lớn: RMSE đạt 1.74 log₁₀ (Tobit) và 1.60 log₁₀ (OLS), kéo *R*² ngoài mẫu xuống −0.47 và −0.24. Phân loại mốc ≥ 3.0 log₁₀ đạt AUROC = 0.733 (KTC 95% [0.417, 1.000]), điểm Brier 0.200 chưa vượt mô hình nền theo nhóm (0.192), mắc 1 ca dương tính giả ở [8] (dự báo 86.2%, thực tế 0.80 log₁₀) và bỏ sót 2 ca âm tính giả trên thực phẩm rắn ([16], [18]).

## Bàn luận

Khoảng hụt 2.0–2.3 log₁₀ trên thực phẩm rắn phản ánh sự tiêu hao nhanh các gốc RONS bởi protein, axit amin, lipid và dịch tiết bề mặt trên thịt gà [2], cá chép [19] hay rau cắt tươi, kết hợp khe rãnh vi mô và màng sinh học tự nhiên che chắn vi khuẩn. Hai ngoại lệ đạt > 3.0 log₁₀ ([16], [18]) đều là bề mặt nông sản trơn gây nhiễm nhân tạo rửa ở pH ≤ 2.8, ít tiết đạm. Do đó, không thể dùng số liệu diệt khuẩn 99.99% trong ống nghiệm để công bố hiệu lực cho dây chuyền rửa thực phẩm rắn bằng PAW pha sẵn: lỗi dương tính giả để lọt mầm bệnh nguy hiểm trực tiếp cho người tiêu dùng, trong khi lỗi âm tính giả làm bỏ sót cấu hình PAW axit mạnh khả thi trên rau quả trơn. Việc cả hai bài rửa vỏ trứng ngay trong buồng phóng điện [4], [7] đều vượt 3.6 log₁₀ sau 60 giây gợi mở chế độ tạo PAW tại chỗ (*in-situ*) đa đầu phun hoặc ghép siêu âm [2], [15] nhằm tái cấp liên tục gốc hoạt tính sống ngắn.

Nghiên cứu có ba giới hạn chính: (1) cỡ mẫu cấp bài nhỏ (*N* = 22, hồi quy *N* = 16) làm giảm lực kiểm định biến pH, thời gian và hạn chế dự báo ngoài mẫu; (2) khuyết pH ở cả 3/3 bài đạm động vật ([2], [19], [20]) khiến hồi quy đa biến chỉ khái quát cho nhóm thực vật; và (3) nền mẫu đồng biến với chế độ tạo PAW, đi kèm 11/22 bài thiếu ORP và 13/22 bài (59.1%) thiếu toàn bộ nồng độ RONS định lượng. Dữ liệu hoàn toàn từ thí nghiệm vi sinh mở (không chứa thông tin cá nhân); mô hình chỉ hỗ trợ sàng lọc giả thuyết, tuyệt đối không thay thế kiểm nghiệm nuôi cấy đếm khuẩn lạc có chuyên gia giám sát trước khi xuất lô. Tóm lại, PAW tạo sẵn trên thực phẩm rắn kém hơn môi trường lỏng/tại chỗ khoảng 2.00–2.31 log₁₀ CFU ngay cả sau khi hiệu chỉnh pH và thời gian; các nghiên cứu tiếp theo cần chuẩn hóa đo pH, ORP, RONS và đối chứng trực tiếp chế độ PAW tại chỗ trên thực phẩm rắn.

## Tài liệu tham khảo

1. J. Shen *et al.*, "Bactericidal effects against *S. aureus* and physicochemical properties of plasma activated water stored at different temperatures," *Sci. Rep.*, vol. 6, Art. no. 28505, 2016, doi: 10.1038/srep28505.
2. T. Royintarat, E. H. Choi, D. Boonyawan, P. Seesuriyachan, and W. Wattanutchariya, "Chemical-free and synergistic interaction of ultrasound combined with plasma-activated water (PAW) to enhance microbial inactivation in chicken meat and skin," *Sci. Rep.*, vol. 10, Art. no. 1559, 2020, doi: 10.1038/s41598-020-58199-w.
3. Z. Wang *et al.*, "Off-site production of plasma-activated water for efficient disinfection: The crucial role of high valence NOx and new chemical pathways," *Water Res.*, vol. 267, Art. no. 122541, 2024, doi: 10.1016/j.watres.2024.122541.
4. C.-M. Lin *et al.*, "The optimization of plasma-activated water treatments to inactivate *Salmonella* Enteritidis (ATCC 13076) on shell eggs," *Foods*, vol. 8, no. 10, Art. no. 520, 2019, doi: 10.3390/foods8100520.
5. M. R. Vaka *et al.*, "Towards the next-generation disinfectant: Composition, storability and preservation potential of plasma activated water on baby spinach leaves," *Foods*, vol. 8, no. 12, Art. no. 692, 2019, doi: 10.3390/foods8120692.
6. P. R. Rotondo *et al.*, "Physicochemical properties of plasma-activated water and associated antimicrobial activity against fungi and bacteria," *Sci. Rep.*, vol. 15, Art. no. 5536, 2025, doi: 10.1038/s41598-025-88369-7.
7. C.-M. Lin *et al.*, "The antibacterial efficacy and mechanism of plasma-activated water against *Salmonella* Enteritidis (ATCC 13076) on shell eggs," *Foods*, vol. 9, no. 10, Art. no. 1491, 2020, doi: 10.3390/foods9101491.
8. R. Mentheour and Z. Machala, "Coupled antibacterial effects of plasma-activated water and pulsed electric field," *Front. Phys.*, vol. 10, Art. no. 895813, 2022, doi: 10.3389/fphy.2022.895813.
9. H. R. Lee *et al.*, "Antimicrobial effects of microwave plasma-activated water with skin protective effect for novel disinfectants in pandemic era," *Sci. Rep.*, vol. 12, Art. no. 5968, 2022, doi: 10.1038/s41598-022-10009-1.
10. F. S. Miranda *et al.*, "Physicochemical characteristics and antimicrobial efficacy of plasma-activated water produced by an air-operated coaxial dielectric barrier discharge plasma," *Water*, vol. 15, no. 23, Art. no. 4045, 2023, doi: 10.3390/w15234045.
11. E. Tsoukou, M. Delit, L. Treint, P. Bourke, and D. Boehm, "Distinct chemistries define the diverse biological effects of plasma activated water generated with spark and glow plasma discharges," *Appl. Sci.*, vol. 11, no. 3, Art. no. 1178, 2021, doi: 10.3390/app11031178.
12. S. Simon *et al.*, "Influence of potable water origin on the physicochemical and antimicrobial properties of plasma activated water," *Plasma Chem. Plasma Process.*, vol. 42, pp. 377–393, 2022, doi: 10.1007/s11090-021-10221-3.
13. Y. Zhai, S. Liu, Q. Xiang, Y. Lyu, and R. Shen, "Effect of plasma-activated water on the microbial decontamination and food quality of thin sheets of bean curd," *Appl. Sci.*, vol. 9, no. 20, Art. no. 4223, 2019, doi: 10.3390/app9204223.
14. Q. Yao *et al.*, "Inhibition of fungal growth and aflatoxin B1 synthesis in *Aspergillus flavus* by plasma-activated water," *Foods*, vol. 12, no. 13, Art. no. 2490, 2023, doi: 10.3390/foods12132490.
15. E. J. Joe and S. C. Min, "Effects of the integrated treatment of plasma-activated water and ultrasound on the microbial inactivation and quality of radish sprouts," *Food Eng. Prog.*, vol. 30, Art. no. 260008, 2026, doi: 10.13050/foodengprog.260008.
16. E. Bakla and U. Bağcı, "Effect of plasma activated water on microbiological quality and shelf-life of strawberries," *Int. J. Innov. Approaches Agric. Res.*, vol. 9, no. 2, pp. 46–66, 2025, doi: 10.29329/ijiaar.2025.1321.1.
17. S. Yoon, I. R. Kwon, and S. C. Min, "Microbial decontamination of mung bean sprouts by washing with plasma-activated water produced using a pilot-scale system," *Food Eng. Prog.*, vol. 30, Art. no. 260009, 2026, doi: 10.13050/foodengprog.260009.
18. E. Evran, B. G. Dasan, E. K. Tayyarcan, and I. H. Boyaci, "Effect of sequential treatment of plasma activated water and bacteriophage on decontamination of *Salmonella* Typhimurium in lettuce," *Food Bioprocess Technol.*, vol. 17, pp. 3790–3799, 2024, doi: 10.1007/s11947-024-03355-7.
19. M. Du, B. Hu, M. Zhang, and X. Liu, "Plasma-activated water combined with chitosan–oregano essential oil coating to prolong the shelf life of carp fillets," *Coatings*, vol. 14, no. 10, Art. no. 1306, 2024, doi: 10.3390/coatings14101306.
20. P. Phan-umong, K. Leksakul, S. Lumyong, J. Kumla, and N. Suwannarach, "Optimization for growth inhibition of microbial in Vannamei white shrimp by plasma activated water," *J. King Mongkut's Univ. Technol. North Bangkok*, vol. 33, no. 2, pp. 516–525, 2023, doi: 10.14416/j.kmutnb.2022.09.003.
21. S. Dhungana *et al.*, "Effectiveness of plasma activated water generated by AC gliding arc discharge for bacterial inactivation on strawberries," *Amrit Res. J.*, vol. 6, no. 1, pp. 64–72, 2025, doi: 10.3126/arj.v6i1.87533.
22. A. Aihaiti, R. Maimaitiyiming, L. Wang, and J. Wang, "Processing of fresh-cut potato using plasma-activated water prepared by decreasing discharge frequency," *Foods*, vol. 12, no. 12, Art. no. 2285, 2023, doi: 10.3390/foods12122285.
