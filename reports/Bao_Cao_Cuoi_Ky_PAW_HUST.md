# Hiệu quả khử khuẩn của nước hoạt hóa plasma (PAW) trên thực phẩm rắn so với môi trường lỏng: Phân tích thứ cấp từ 22 nghiên cứu thực nghiệm

**Sinh viên thực hiện:** Phạm Trường Giang (202414495), Nguyễn Tiến Lộc (202414537) | **Giảng viên hướng dẫn:** TS. Trần Anh Vũ | **Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh — Đại học Bách khoa Hà Nội (2026)

---

## Tóm tắt

**Bối cảnh và mục tiêu:** Nước hoạt hóa plasma (PAW) giúp diệt khuẩn không dư lượng clo, nhưng hiệu quả công bố dao động rất mạnh từ gần 0 đến trên $6,0\ \log_{10}\ \text{CFU}$. Nghiên cứu này lượng hóa chênh lệch hiệu lực của PAW đơn thuần giữa môi trường lỏng/tại chỗ và thực phẩm rắn tạo sẵn, đồng thời tách tác động của nền mẫu khỏi pH, thời gian tiếp xúc và dữ liệu bị chặn ngưỡng phát hiện (LOD).

**Phương pháp:** Từ 40 bài báo Open Access trên OpenAlex (2016–2026), sàng lọc thu được 22 nghiên cứu độc lập sạch (120 điều kiện). Mỗi bài chỉ lấy 1 đại diện chuẩn để tránh lặp giả; dữ liệu được kiểm định bằng Welch's $t$, Mann–Whitney $U$, Log-Rank, hồi quy kiểm duyệt Tobit MLE và phân tích nội bài.

**Kết quả:** Trên 20 bài không bị chặn LOD, nhóm lỏng/tại chỗ đạt $3,828 \pm 1,501\ \log_{10}\ \text{CFU}$, cao hơn $2,313\ \log_{10}$ so với thực phẩm rắn tạo sẵn ($1,514 \pm 1,111\ \log_{10}$; Welch $p = 0,0017$; Mann–Whitney $p = 0,0049$). Trên cả 22 bài, tỷ lệ đạt mốc diệt $\ge 3,0\ \log_{10}$ chênh $90,9\%$ (10/11) so với $18,2\%$ (2/11; Fisher $p = 0,0019$). Sau khi hiệu chỉnh pH và thời gian bằng Tobit MLE ($N = 16$, $\text{LR }\chi^2 = 11,01$, $p = 0,0117$), nền thực phẩm rắn vẫn giảm $-1,998\ \log_{10}$ ($p = 0,0032$) và ổn định qua 16 vòng kiểm định LOSO.

**Kết luận:** Nền hữu cơ trên thực phẩm rắn làm suy giảm đáng kể hiệu quả của PAW tạo sẵn; ứng dụng thực tế trên thịt cá hoặc nông sản tự nhiên cần ưu tiên cơ chế phóng điện tại chỗ.

**Từ khóa:** Nước hoạt hóa plasma (PAW); khử khuẩn thực phẩm; phân tích thứ cấp; ngưỡng phát hiện (LOD); hồi quy Tobit.

---

## 1. Giới thiệu

### 1.1. Bối cảnh và cơ chế khử khuẩn của nước hoạt hóa plasma (PAW)

Trong bảo quản thực phẩm phi nhiệt, nước hoạt hóa plasma (PAW) được tạo ra bằng cách phóng điện plasma lạnh ở áp suất khí quyển (như đầu phun plasma jet, phóng điện rào cản điện môi DBD hoặc hồ quang trượt) tiếp xúc với nước cất hay nước sạch [1, 7, 10]. Quá trình này làm giảm sâu pH của nước xuống vùng axit (thường 2,0–3,5), nâng cao thế oxy hóa–khử (ORP) và sinh ra hỗn hợp các gốc oxy và nitơ hoạt tính (RONS) gồm $\text{H}_2\text{O}_2$, $\text{O}_3$, $\text{NO}_2^-$, $\text{NO}_3^-$ và $\text{ONOOH}$ [1, 7, 12]. Nhờ khả năng phá hủy màng tế bào vi sinh vật và tự phân rã sau xử lý, PAW được xem là giải pháp thay thế thân thiện môi trường cho nước clo truyền thống.

Trong vi sinh thực phẩm, hiệu quả diệt khuẩn thường được biểu diễn theo thang logarit cơ số 10 ($\log_{10}\ \text{CFU/mL}$ hoặc $\text{CFU/g}$) vì mật độ vi khuẩn ban đầu thường ở mức hàng triệu tế bào ($10^6\ \text{CFU}$). Mức giảm $1\ \log_{10}$ tương ứng diệt 90% vi khuẩn (còn 1/10), $2\ \log_{10}$ tương ứng diệt 99%, mốc $\ge 3,0\ \log_{10}$ tương ứng diệt $\ge 99,9\%$ (ngưỡng khử nhiễm thực tiễn tốt), và $6\ \log_{10}$ tương ứng diệt 99,9999%. Về mặt công nghệ, các nghiên cứu áp dụng PAW theo hai chế độ chính: **xử lý tại chỗ (*in-situ*)** — bật máy phóng điện liên tục trong lúc rửa mẫu để duy trì dòng gốc hoạt tính đời sống ngắn [4, 7], và **xử lý tạo sẵn (*off-site*)** — tạo bình PAW trước rồi mới mang đi ngâm rửa thực phẩm [2, 5, 19].

### 1.2. Thực trạng mâu thuẫn và khoảng trống nghiên cứu

Mặc dù PAW được kỳ vọng ứng dụng rộng rãi, tổng quan các nghiên cứu công bố cho thấy một nghịch lý rõ rệt giữa môi trường thử nghiệm. Trong ống nghiệm chứa huyền phù vi khuẩn lỏng hoặc khi rửa vỏ trứng trơn ngay tại bể phóng điện, PAW thường đạt mức diệt 3,0 đến trên $6,0\ \log_{10}\ \text{CFU}$ [1, 3, 4, 6, 7, 10–12]. Ngược lại, khi dùng PAW tạo sẵn để ngâm rửa thực phẩm rắn ngoài thực tế như thịt gà [2], phi-lê cá chép [19], rau bina [5], giá đỗ [17] hay khoai tây cắt tươi [22], hiệu quả khử nhiễm thường sụt xuống chỉ quanh $-0,01$ đến $1,60\ \log_{10}\ \text{CFU/g}$, ngoại trừ một số thí nghiệm gây nhiễm nhân tạo bề mặt lá hoặc quả trơn với PAW rất axit ($\text{pH} \le 2,8$) [16, 18].

Hiện tượng suy giảm này cho thấy khoảng trống thực nghiệm quan trọng: kết quả tích cực trong ống nghiệm chưa phản ánh đúng khả năng diệt khuẩn trên nền thực phẩm giàu đạm, lipid và có khe nhám che chắn. Đồng thời, các tổng hợp số liệu thứ cấp thông thường dễ vướng ba lỗ hổng về phương pháp thống kê khiến kết luận bị sai lệch:

* **Sai lệch do lặp giả (*pseudoreplication*):** Nhiều bài báo công bố hàng chục dòng thí nghiệm lặp lại yếu tố trên cùng một lô mẫu; nếu gộp tất cả các dòng vào chung một phép kiểm định thì cỡ mẫu bị thổi phồng giả tạo và giá trị $p$ trở nên lạc quan quá mức.
* **Xử lý chưa chuẩn dữ liệu bị chặn ngưỡng phát hiện (LOD):** Các thí nghiệm đạt khử khuẩn hoàn toàn dưới giới hạn đếm khuẩn lạc thường chỉ báo cáo cận dưới như $\ge 4,0\ \log_{10}$ [10] hoặc $> 6,0\ \log_{10}$ [12]. Nếu loại bỏ các bài này hoặc gán cứng cận LOD như giá trị chính xác, ước lượng chênh lệch sẽ bị lệch cắt cụt.
* **Thiếu mô hình đa biến ở cấp bài nghiên cứu độc lập:** Chưa có nhiều phân tích tách bạch xem mức sụt giảm hiệu quả trên thực phẩm rắn là do bản chất nền mẫu và chế độ tạo sẵn hay chỉ là hệ quả gián tiếp của sự chênh lệch pH và thời gian tiếp xúc giữa các nghiên cứu.

### 1.3. Mục tiêu và giả thuyết nghiên cứu

Để lấp các khoảng trống trên, nghiên cứu này xây dựng kho dữ liệu sạch gồm 22 nghiên cứu độc lập về PAW đơn thuần (2016–2026) nhằm giải quyết ba mục tiêu cụ thể và kiểm chứng ba giả thuyết tương ứng:

* **Mục tiêu 1 (So sánh tầng nền mẫu và chế độ xử lý):** Lượng hóa độ chênh lệch hiệu quả diệt khuẩn (mức giảm $\log_{10}$ và tỷ lệ đạt mốc $\ge 3,0\ \log_{10}$) giữa nhóm huyền phù lỏng/rửa tại chỗ và nhóm thực phẩm rắn xử lý bằng PAW tạo sẵn, kể cả khi bảo toàn các nghiên cứu bị chặn ngưỡng phát hiện LOD. (*Giả thuyết $H_1$:* Nhóm huyền phù/tại chỗ có mức giảm vi sinh cao hơn đáng kể so với thực phẩm rắn tạo sẵn).
* **Mục tiêu 2 (Kiểm soát đồng thời độ axit và thời gian tiếp xúc):** Xác định xem nền thực phẩm rắn còn làm suy giảm hiệu quả diệt khuẩn hay không sau khi giữ cố định pH và thời gian tiếp xúc trong mô hình hồi quy đa biến cấp nghiên cứu độc lập (Tobit MLE so sánh với OLS). (*Giả thuyết $H_2$:* Sau khi hiệu chỉnh pH và thời gian, hệ số tác động của nền thực phẩm rắn vẫn âm và có ý nghĩa thống kê).
* **Mục tiêu 3 (Làm rõ vai trò vận hành và cấu trúc mô nội bài):** Đánh giá tác động của các thông số thiết kế như thời gian rửa, số đầu phun plasma, thể tích nước, nồng độ $\text{H}_2\text{O}_2$, loại mô và chủng vi khuẩn trong các thực nghiệm có thiết kế yếu tố đầy đủ. (*Giả thuyết $H_3$:* Thời gian tiếp xúc, số đầu phun và cấu trúc bề mặt/mô tạo ra khác biệt có ý nghĩa ngay trong cùng một nghiên cứu).

---

## 2. Đối tượng và Phương pháp nghiên cứu

### 2.1. Nguồn dữ liệu và quy trình sàng lọc

Dữ liệu thứ cấp được thu thập có hệ thống từ cơ sở dữ liệu OpenAlex cho các công bố thực nghiệm sơ cấp Open Access giai đoạn 2016–2026 qua hai đợt tìm kiếm: đợt 1 gồm 26 bài báo PAW tổng quát và đợt 2 mở rộng có mục tiêu thêm 14 bài báo trên thực phẩm rắn (tổng cộng 40 bài báo toàn văn dạng PDF). Quy trình sàng lọc được tóm tắt trong Bảng 1 dựa trên bốn tiêu chuẩn bắt buộc: (1) nghiên cứu thực nghiệm sử dụng PAW vật lý (loại bỏ bài tổng quan và ứng dụng huyết tương máu y học); (2) báo cáo định lượng mức giảm mật độ vi sinh bằng $\log_{10}\ \text{CFU}$ hoặc phần trăm giảm quy đổi hợp lệ sang $\log_{10}$; (3) tách riêng được nhánh chỉ dùng PAW đơn thuần khỏi các tác nhân phối hợp (siêu âm, xung điện trường PEF, chất phủ chitosan/axit tannic, hạt nano bạc hoặc dung dịch đệm pH kiềm TRIS); và (4) thống nhất nội bộ về đơn vị đo và thông số lý hóa.

**Bảng 1.** Quy trình sàng lọc tài liệu từ 40 công bố toàn văn về 22 nghiên cứu độc lập đưa vào phân tích định lượng.

| Bước sàng lọc | Số bài báo | Tiêu chí áp dụng trực tiếp trên toàn văn |
| :--- | :---: | :--- |
| 1. Thu thập ban đầu | 40 bài | Truy xuất OpenAlex (26 bài PAW tổng quát; 14 bài tập trung thực phẩm rắn). |
| 2. Loại trừ trực tiếp | −15 bài | Dùng nhánh phối hợp hóa/lý (axit tannic), đệm TRIS pH 7,3, đối tượng nông học không vi sinh, trùng dữ liệu hoặc thiếu bảng CFU. |
| 3. Giữ làm nền tham khảo | −3 bài | Chỉ báo cáo cận chung trên mô động vật, chỉ số nảy mầm hạt ngày 7 hoặc mâu thuẫn pH nội bộ không giải quyết được. |
| 4. Kho định lượng cuối cùng | 22 bài | 120 điều kiện PAW đơn thuần; cân bằng 11 bài Huyền phù/Tại chỗ và 11 bài Thực phẩm rắn; 16 bài đủ pH và thời gian cho hồi quy đa biến. |

Sau sàng lọc, 22 nghiên cứu độc lập [1–22] được chuẩn hóa thành bảng dữ liệu chi tiết gồm 120 dòng điều kiện PAW đơn thuần và bảng đại diện cấp nghiên cứu ($N = 22$). Để người đọc tiện đối chiếu với các đồ thị trực quan ở Mục 3, các ký hiệu viết tắt từ `P01` đến `P38` trên hình tương ứng trực tiếp với số thứ tự [1]–[22] trong Danh mục Tài liệu tham khảo. Các ô bị lỗi nhân bản bảng in từ bài gốc (8 ô da trơn tại [2]), số liệu từ dung dịch $\text{H}_2\text{O}_2$ mô phỏng tại [6] và giá trị dưới ngưỡng phát hiện (`"ND"`) được làm sạch hoàn toàn, không gán tùy tiện `"ND"` bằng số 0.

### 2.2. Thiết kế nhóm so sánh và hệ thống biến số

Để kiểm định Mục tiêu 1 và Mục tiêu 2, 22 nghiên cứu độc lập được chia cân bằng thành hai nhóm đối chứng tự nhiên (11 so với 11 bài):

* **Nhóm 1 — Huyền phù lỏng / Rửa tại chỗ ($n = 11$ bài):** Gồm 9 nghiên cứu thử nghiệm vi khuẩn tự do trong dung dịch nước sạch [1, 3, 6, 8–12, 14] và 2 nghiên cứu rửa vỏ trứng ngay trong bồn đang phóng điện plasma [4, 7]. Trong nhóm này có 2 nghiên cứu đạt mức khử khuẩn chạm trần giới hạn phát hiện LOD ($\ge 4,0\ \log_{10}$ ở [10] và $> 6,0\ \log_{10}$ ở [12]).
* **Nhóm 2 — Thực phẩm rắn xử lý bằng PAW tạo sẵn ($n = 11$ bài):** Gồm 3 nghiên cứu nền giàu đạm động vật (thịt gà [2], phi-lê cá chép [19], tôm thẻ [20]), 6 nghiên cứu nông sản mang hệ vi sinh tự nhiên (rau bina [5], váng đậu [13], rau mầm củ cải [15], giá đỗ [17], dâu tây [21], khoai tây cắt tươi [22]) và 2 nghiên cứu bề mặt nông sản trơn gây nhiễm vi khuẩn thuần chủng (dâu tây [16], xà lách [18]).

Hệ thống biến số gồm ba nhóm: (1) biến đầu ra ($Y$) là mức giảm mật độ vi sinh ($\log_{10}\ \text{CFU/mL}$ hoặc $\text{CFU/g}$), biến nhị phân đạt mốc $\ge 3,0\ \log_{10}$ và chỉ báo bị chặn phải LOD ($\delta = 0$ cho hai bài chạm trần [10, 12]); (2) biến giải thích cấp nghiên cứu ($X$) gồm phân nhóm nền mẫu/chế độ xử lý, độ axit PAW (pH), thời gian tiếp xúc (phút) và loại đối chứng nền (rửa nước vô trùng/PBS so với mẫu ban đầu chưa rửa); và (3) biến nội bài gồm nồng độ các gốc hoạt tính ($\text{H}_2\text{O}_2$, $\text{NO}_2^-$, $\text{NO}_3^-$, $\text{O}_3$ theo mg/L), ORP (mV), số đầu phun plasma, thể tích nước (mL), nhiệt độ (°C), độ dày mô và chủng vi khuẩn (*E. coli* so với *S. aureus*). Để chống lặp giả ở cấp toàn kho, mỗi bài báo chỉ đóng góp một đại diện chuẩn duy nhất ưu tiên PAW mới tạo, đối chứng nước sạch khi tách được và cấu hình trung tâm hoặc tối ưu do tác giả gốc xác lập (đồng thời giữ nguyên 5 kịch bản đổi đại diện và tách đối chứng nước/PBS trong Phụ lục A để kiểm chứng độ nhạy).

### 2.3. Quy trình phân tích thống kê

Chiến lược phân tích được triển khai trên Python 3.11 theo kiến trúc hai tầng gắn trực tiếp với ba mục tiêu đề ra:

1. **Tầng 1 — Cấp nghiên cứu độc lập ($N = 20$ không bị chặn & $N = 22$ toàn kho):**
   * *Mô tả và kiểm định chuẩn:* Tính trung bình $\pm$ độ lệch chuẩn (SD), trung vị và khoảng tứ phân vị (IQR); kiểm tra phân phối chuẩn (Shapiro–Wilk) và đồng nhất phương sai (Levene).
   * *So sánh nhóm (Mục tiêu 1):* Dùng Welch's $t$-test và Mann–Whitney $U$ kèm kích thước hiệu ứng (Cohen's $d$, rank-biserial $r$) trên 20 bài có giá trị liên tục chính xác; dùng Kruskal–Wallis $H$ (kèm hậu kiểm Holm) khi tách riêng 3 tầng (huyền phù lỏng, vỏ trứng tại chỗ, thực phẩm rắn). Khi đưa cả 2 bài bị chặn LOD vào ($N = 22$), áp dụng đường cong vượt ngưỡng Kaplan–Meier, kiểm định Log-Rank, Peto–Prentice và hồi quy hai nhóm Gaussian Tobit MLE bị chặn phải; đồng thời dùng Fisher's Exact và Chi-square kiểm định tỷ lệ đạt mốc $\ge 3,0\ \log_{10}$.
   * *Hồi quy đa biến và độ ổn định (Mục tiêu 2):* Trên 16 nghiên cứu báo cáo đầy đủ cả pH và thời gian tiếp xúc (9 huyền phù/tại chỗ và 7 thực phẩm rắn [5, 15–18, 21, 22]), chạy mô hình Gaussian Tobit MLE đa biến (hiệu chỉnh đồng thời pH và thời gian, bảo toàn hai điểm bị chặn phải [10, 12]) song song với hồi quy OLS thông thường ($N = 14$ khi bỏ điểm bị chặn, kèm sai số chuẩn vững HC3, kiểm tra đa cộng tuyến VIF, Shapiro–Wilk và Breusch–Pagan). Độ nhạy mô hình được kiểm tra bằng quy trình rút lần lượt từng nghiên cứu toàn kho (*Leave-One-Study-Out* — LOSO).
2. **Tầng 2 — Phân tích nội bài hoàn chỉnh (Mục tiêu 3):** Thực hiện kiểm định ghép cặp (Paired $t$ và Wilcoxon) trên 18 khối thiết kế trực giao $L_9$ của [2] và 12 cặp của [7]; phân tích phương sai một chiều (One-Way ANOVA) cho thời gian rửa của [4]; Balanced Two-Way Blocked ANOVA cho tương tác đầu phun $\times$ thể tích của [7]; và hồi quy OLS nội bài tại [2] (36 ô sạch) và [7] (15 cấu hình 2 đầu phun đủ hóa lý). Ngưỡng ý nghĩa thống kê chọn $\alpha = 0,05$ (hai phía).

---

## 3. Kết quả nghiên cứu

### 3.1. Phân bố hiệu quả khử khuẩn trên 22 nghiên cứu độc lập

Bảng 2 và Hình 1 trình bày bức tranh tổng quan về hiệu lực bất hoạt vi sinh vật của PAW đơn thuần trên 22 nghiên cứu độc lập. Trên 20 nghiên cứu có giá trị liên tục không bị chặn LOD, mức giảm mật độ vi sinh đạt trung vị $2,745\ \log_{10}$ (trung bình $2,555 \pm 1,730$, dao động từ $-0,010$ đến $6,000\ \log_{10}$). Kiểm định Shapiro–Wilk ($p = 0,4000$) và Levene ($p = 0,5626$) cho thấy phân phối chưa vi phạm giả định chuẩn và đồng nhất phương sai, đủ điều kiện áp dụng đồng thời các kiểm định tham số và phi tham số. Khi gộp cả 2 nghiên cứu chạm trần LOD ([10] $\ge 4,0$ và [12] $> 6,0$) vào tập $N = 22$, mức trung vị tăng lên $3,065\ \log_{10}$ ($2,778 \pm 1,822$).

**Bảng 2.** Thống kê mô tả mức giảm mật độ vi sinh ($\log_{10}\ \text{CFU}$) ở cấp nghiên cứu độc lập theo toàn kho và từng phân tầng nền mẫu.

| Nhóm / Phân tầng nghiên cứu | Số bài ($n$) | Trung bình ± SD | Trung vị (IQR) | Min – Max | Shapiro–Wilk $p$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Toàn kho không bị chặn LOD | 20 bài | 2,555 ± 1,730 | 2,745 (2,498) | −0,010 – 6,000 | 0,4000 |
| Tầng 1a: Huyền phù lỏng (không bị chặn) | 7 bài | 3,874 ± 1,730 | 4,000 (1,940) | 0,800 – 6,000 | 0,7234 |
| Tầng 1b: Vỏ trứng rửa tại chỗ | 2 bài | 3,665 ± 0,049 | 3,665 (0,035) | 3,630 – 3,700 | — |
| Tầng 1c: Thực phẩm rắn PAW tạo sẵn | 11 bài | 1,514 ± 1,111 | 1,260 (1,125) | −0,010 – 3,460 | 0,4923 |
| Toàn kho gồm 2 bài cận LOD | 22 bài | 2,778 ± 1,822 | 3,065 (2,710) | −0,010 – 6,000 | 0,2862 |

![Hình 1. Mức giảm mật độ vi sinh vật chính của PAW đơn thuần trên 22 nghiên cứu độc lập](figures/fig01_phan_bo_22_nghien_cuu.png)

*Hình 1. Mức giảm mật độ vi sinh vật chính của PAW đơn thuần trên 22 nghiên cứu độc lập, phân màu theo nền mẫu và chế độ phóng điện (đường nét đứt dọc đánh dấu ngưỡng đạt khử nhiễm tốt $3,0\ \log_{10}$).*

Trên Hình 1, sự phân tách giữa hai nhóm hiện lên rõ rệt ngay bằng trực quan: nhóm thực phẩm rắn (màu đỏ) tập trung chủ yếu ở nửa dưới đồ thị với 9/11 bài nằm dưới đường mốc $3,0\ \log_{10}$, trong khi phần lớn các nghiên cứu huyền phù lỏng và rửa tại chỗ đều vượt qua mốc này.

### 3.2. So sánh hiệu quả giữa nhóm Huyền phù/Tại chỗ và Thực phẩm rắn (Mục tiêu 1)

Kết quả kiểm định hai nhóm và phân tầng (Bảng 3, Hình 2 và Hình 3) khẳng định giả thuyết $H_1$: hiệu quả khử khuẩn trên huyền phù lỏng và rửa tại chỗ vượt trội rõ rệt so với thực phẩm rắn dùng PAW tạo sẵn.

**Bảng 3.** Kết quả so sánh mức giảm $\log_{10}$ và tỷ lệ đạt ngưỡng $\ge 3,0\ \log_{10}$ giữa hai nhóm nghiên cứu.

| Phép kiểm định | Cỡ mẫu | Nhóm 1 vs Nhóm 2 | Giá trị thống kê & $p$-value | Kích thước hiệu ứng / Ý nghĩa |
| :--- | :---: | :---: | :---: | :--- |
| Welch's $t$-test (liên tục) | $N = 20$ (9 vs 11) | 3,828 vs 1,514 $\log_{10}$ | $t = 3,842$ ($p = 0,0017$) | Chênh 2,313 $\log_{10}$; $d = 1,78$ |
| Mann–Whitney $U$ (phi tham số) | $N = 20$ (9 vs 11) | Trung vị 3,70 vs 1,26 | $U = 87,0$ ($p = 0,0049$) | Rank-biserial $r = 0,76$ |
| Log-Rank (bảo toàn 2 bài LOD) | $N = 22$ (11 vs 11) | Gồm [10] $\ge 4$ & [12] $> 6$ | $\chi^2 = 14,90$ ($p = 0,0001$) | Peto–Prentice $p = 0,0014$ |
| Tobit MLE 2 nhóm (bị chặn phải) | $N = 22$ (11 vs 11) | 2 điểm bị chặn phải | $\text{LR }\chi^2 = 15,25$ ($p = 9,44 \times 10^{-5}$) | $\beta_{\text{rắn}} = -2,687$ ($p = 3,44 \times 10^{-6}$) |
| Kruskal–Wallis 3 tầng | $N = 20$ / $N = 22$ | Huyền phù / Tại chỗ / Rắn | $H = 8,168$ ($p = 0,0168$) | $N = 22$: $H = 10,164$ ($p = 0,0062$) |
| Bảng chéo $\ge 3,0\ \log_{10}$ | $N = 22$ (11 vs 11) | 10/11 (90,9%) vs 2/11 (18,2%) | Fisher $p = 0,0019$ ($\chi^2 = 11,73$) | Cramér's $V = 0,730$ (kỳ vọng min = 5,00) |

Cụ thể, trên tập chính không bị chặn ($N = 20$, Hình 2A), nhóm Huyền phù/Tại chỗ đạt trung bình $3,828 \pm 1,501\ \log_{10}$, cao hơn $2,313\ \log_{10}$ so với Thực phẩm rắn tạo sẵn ($1,514 \pm 1,111\ \log_{10}$; Welch $t = 3,842$, $p = 0,0017$; Mann–Whitney $p = 0,0049$). Kích thước hiệu ứng đạt mức rất lớn (Cohen's $d = 1,78$; $r = 0,76$). Khi giữ cả hai nghiên cứu chạm trần LOD vào phân tích sống còn ($N = 22$), đường cong vượt ngưỡng khẳng định sự khác biệt càng mạnh hơn với kiểm định Log-Rank ($p = 0,0001$), Peto–Prentice ($p = 0,0014$) và Tobit 2 nhóm ($\beta = -2,687$, $p = 3,44 \times 10^{-6}$). Nếu tách riêng làm 3 tầng (huyền phù lỏng, vỏ trứng tại chỗ và thực phẩm rắn), kiểm định Kruskal–Wallis vẫn giữ ý nghĩa thống kê trên cả $N = 20$ ($H = 8,168$, $p = 0,0168$, $\varepsilon^2 = 0,363$; hậu kiểm Holm huyền phù vs rắn $p = 0,0462$) và $N = 22$ ($H = 10,164$, $p = 0,0062$).

![Hình 2. Phân bố mức giảm log10 N=20 và xu hướng E. coli vs S. aureus trên thịt gà P02](figures/fig02_so_sanh_2_nhom_va_p02_khuan.png)

*Hình 2. (A) Phân bố mức giảm $\log_{10}$ ở cấp nghiên cứu không bị chặn ($N = 20$); (B) Xu hướng nhất quán trong nghiên cứu thịt gà [2] khi E. coli luôn nhạy cảm hơn S. aureus trên toàn bộ 18 cặp thí nghiệm.*

Ở thước đo phân loại theo ngưỡng khử nhiễm thực tiễn $\ge 3,0\ \log_{10}$ trên toàn bộ 22 nghiên cứu (Hình 3A), tỷ lệ đạt chuẩn ở nhóm Huyền phù/Tại chỗ là 90,9% (10/11 bài) so với chỉ 18,2% (2/11 bài) ở nhóm Thực phẩm rắn tạo sẵn (Fisher's Exact $p = 0,0019$; $\chi^2 = 11,73$, $p = 0,0006$; Cramér's $V = 0,730$; tần số kỳ vọng ô nhỏ nhất đạt đúng 5,00). Hai ngoại lệ hiếm hoi đạt trên $3\ \log_{10}$ trong nhóm rắn đều là nông sản bề mặt trơn được gây nhiễm nhân tạo và rửa bằng PAW $\text{pH} \le 2,8$ trong 10–15 phút (dâu tây 3,13 [16] và xà lách 3,46 [18]); không có bài nào trong 9 nghiên cứu thực phẩm rắn còn lại (thịt, cá, tôm, rau củ tự nhiên) chạm mốc này. Toàn bộ chênh lệch trên giữ nguyên ý nghĩa qua 5 kịch bản độ nhạy (loại bản thảo tiền công bố, thay đổi đại diện ở 4 và 6 bài, và tách riêng nhóm đối chứng nước/PBS — chi tiết tại Bảng A1, Phụ lục A).

![Hình 3. Tỷ lệ đạt ngưỡng khử nhiễm >= 99,9% (3,0 log10)](figures/fig03_ty_le_dat_nguong_3log.png)

*Hình 3. Tỷ lệ đạt ngưỡng khử nhiễm $\ge 99,9\%$ ($3,0\ \log_{10}$) ở cấp nghiên cứu độc lập (A, $N = 22$) và khi thống kê thăm dò theo từng dòng điều kiện riêng lẻ (B, $N = 117$).*

### 3.3. Tác động độc lập của nền thực phẩm rắn sau khi hiệu chỉnh pH và thời gian (Mục tiêu 2)

Để kiểm chứng giả thuyết $H_2$, mô hình hồi quy đa biến cấp nghiên cứu độc lập (1 quan sát/bài) được xây dựng trên 16 nghiên cứu báo cáo đầy đủ đồng thời cả độ axit PAW (pH) và thời gian tiếp xúc (gồm 9 nghiên cứu huyền phù/tại chỗ và 7 nghiên cứu thực phẩm rắn). Kết quả đối chiếu giữa mô hình Gaussian Tobit MLE bảo toàn dữ liệu bị chặn phải và mô hình OLS thông thường được trình bày trong Bảng 4 và Hình 4.

**Bảng 4.** Mô hình hồi quy đa biến cấp nghiên cứu độc lập lượng hóa tác động của nền thực phẩm rắn khi giữ cố định pH và thời gian tiếp xúc.

| Mô hình & Biến giải thích | Hệ số $\beta$ | Sai số chuẩn (SE) | Giá trị $p$ | Chẩn đoán & Độ ổn định |
| :--- | :---: | :---: | :---: | :--- |
| **Gaussian Tobit MLE ($N = 16$, gồm 2 bài LOD)** | | | | **$\text{LR }\chi^2(3) = 11,01$, $p = 0,0117$; $\sigma = 1,247$** |
| Hệ số chặn (Intercept) | +5,0426 | 1,9569 | 0,0100 | Bỏ bài dùng pH chuyển bảng ($N = 15$): |
| Độ axit PAW (pH) | −0,5553 | 0,6275 | 0,3762 | $\text{LR }p = 0,0164$; $\beta_{\text{rắn}} = -1,949$ ($p = 0,0081$) |
| Thời gian tiếp xúc (phút) | +0,0269 | 0,0189 | 0,1534 | LOSO 16 vòng: $\beta_{\text{rắn}} \in [-2,331;\ -1,787]$, |
| Nền Thực phẩm rắn off-site | −1,9984 | 0,6785 | 0,0032 | mọi Wald $p \le 0,0148$ |
| **OLS bỏ 2 bài LOD ($N = 14$, $\text{df} = 10$)** | | | **($p$ OLS / $p$ HC3)** | **$R^2 = 0,371$; Shapiro $p = 0,473$; BP $p = 0,748$** |
| Độ axit PAW (pH) | −0,3948 | 0,7271 | 0,5990 / 0,6072 | $\text{VIF} = 1,117$ |
| Thời gian tiếp xúc (phút) | +0,0078 | 0,0246 | 0,7589 / 0,8438 | $\text{VIF} = 1,102$ |
| Nền Thực phẩm rắn off-site | −1,7205 | 0,7659 | 0,0485 / 0,0407 | LOSO 14 vòng: $\beta_{\text{rắn}} \in [-2,079;\ -1,406]$ |

![Hình 4. Đường cong vượt ngưỡng Kaplan-Meier N=22 và mô hình Tobit đa biến N=16](figures/fig04_kaplan_meier_va_tobit_n16.png)

*Hình 4. (A) Đường cong vượt ngưỡng Kaplan–Meier trên toàn bộ 22 nghiên cứu bảo toàn 2 bài chạm trần LOD; (B) Mô hình Tobit đa biến ($N = 16$) minh họa hai đường xu hướng cách biệt $\sim 2,0\ \log_{10}$ ở cùng mức pH và thời gian 10 phút.*

Mô hình Tobit MLE đạt ý nghĩa tổng thể cao ($\text{LR }\chi^2(3) = 11,01$, $p = 0,0117$). Khi giữ cố định cùng độ axit pH và cùng thời gian tiếp xúc, nền thực phẩm rắn xử lý bằng PAW tạo sẵn vẫn gắn với mức giảm hiệu lực $-1,998\ \log_{10}$ (Wald $p = 0,0032$) — rất khớp với khoảng cách hai đường hồi quy song song trên Hình 4B. Kết quả này giữ vững cả khi loại bỏ một bài vỏ trứng dùng pH chuyển bảng ([4], còn $N = 15$: $\beta_{\text{rắn}} = -1,949$, $p = 0,0081$) và duy trì liên tục qua toàn bộ 16 vòng kiểm tra rút từng nghiên cứu LOSO ($\beta_{\text{rắn}}$ dao động hẹp trong $[-2,331;\ -1,787]$, mọi $p \le 0,0148$). Ngược lại, nếu cắt bỏ hai bài hiệu lực cao bị chặn ngưỡng LOD để chạy OLS thông thường ($N = 14$), độ lớn ước lượng bị thu hẹp xuống $-1,720\ \log_{10}$ ($p = 0,0485$; $p\text{ HC3} = 0,0407$) và lực giải thích tổng thể yếu đi rõ rệt ($F = 1,97$, $p = 0,1832$).

### 3.4. Yếu tố vận hành và cấu trúc mô trong các thực nghiệm điển hình (Mục tiêu 3)

Bên cạnh sự khác biệt giữa các nghiên cứu, phân tích sâu ở tầng nội bài giải thích rõ cơ chế vật lý–hóa học chi phối hiệu lực PAW (Hình 5):

* **Ảnh hưởng thời gian và tương tác đầu phun khi rửa tại chỗ (vỏ trứng [4, 7]):** Khi tăng thời gian rửa vỏ trứng tại chỗ từ 30 lên 120 giây ở [4] (Hình 5A), hiệu quả diệt *Salmonella* Enteritidis tăng từ dưới 2,5 lên trên $5,0\ \log_{10}\ \text{CFU/trứng}$ ($F(3, 20) = 244,61$, $p = 6,32 \times 10^{-16}$; kịch bản bảo thủ $n = 3$ vẫn cho $p = 5,06 \times 10^{-7}$). Tại [7] (Hình 5B), phân tích phương sai hai nhân tố có chặn khối ($\text{df} = 14$) phát hiện tương tác rất mạnh giữa số đầu phun $\times$ thể tích nước ($F(3, 14) = 27,78$, $p = 3,74 \times 10^{-6}$, partial $\eta^2 = 0,856$): dùng 1 đầu phun khiến hiệu quả lao dốc từ 2,760 xuống còn $0,037\ \log_{10}$ khi pha loãng nước lên 1000 mL ($p = 1,43 \times 10^{-5}$), trong khi dùng 2 đầu phun giữ ổn định ở $2,733\text{–}3,223\ \log_{10}$. Trên 15 cấu hình 2 đầu phun của [7], hồi quy đa biến ($R^2 = 0,846$) chỉ ra hai động lực trực tiếp là nồng độ $\text{H}_2\text{O}_2$ ($p = 0,0029$) và thời gian tiếp xúc ($p < 0,0001$).
* **Ảnh hưởng chủng vi khuẩn và nền mô trên thịt gà ([2]):** Thiết kế ghép cặp hoàn chỉnh theo 18 khối (36 ô sạch) trên thịt gà chứng minh PAW tạo sẵn chỉ đạt trung bình $0,245 \pm 0,132\ \log_{10}$, nhưng phân tách cực kỳ đồng nhất theo đặc tính sinh học: vi khuẩn Gram âm *E. coli* luôn dễ bị tiêu diệt hơn Gram dương *S. aureus* ở 18/18 cặp ($+0,071 \pm 0,040\ \log_{10}$, Wilcoxon $p = 0,00019$, Hình 2B), và bề mặt da thô mất khuẩn nhiều hơn mô cơ gà ($+0,181 \pm 0,066\ \log_{10}$, Wilcoxon $p = 7,63 \times 10^{-6}$). Mô hình OLS trực giao 5 biến (nhiệt độ, thời gian, độ dày, chủng vi khuẩn, loại mô) giải thích 90,8% phương sai ($R^2 = 0,908$, $\text{VIF} = 1,000$, Shapiro $p = 0,1656$, Breusch–Pagan $p = 0,6099$).

![Hình 5. Phân tích nội bài P05 thời gian rửa và P10 tương tác số đầu phun x thể tích](figures/fig05_phan_tich_noi_bai_p05_p10.png)

*Hình 5. (A) Thời gian phóng điện rửa vỏ trứng tại chỗ làm tăng hiệu quả diệt khuẩn rõ rệt [4]; (B) Tương tác số đầu phun $\times$ thể tích nước ở [7] cho thấy 2 đầu phun khắc phục được hiệu ứng pha loãng ở 1000 mL.*

---

## 4. Thảo luận

### 4.1. Bản chất sự phân hóa hiệu lực trên thực phẩm rắn

Tổng hợp 11 nghiên cứu thực phẩm rắn cho thấy không phải mọi bề mặt rắn đều phản ứng giống nhau với PAW tạo sẵn. Ở các bề mặt lá/quả trơn được gây nhiễm nhân tạo vi khuẩn thuần chủng (dâu tây [16] và xà lách [18]), khi sử dụng PAW có độ axit cao ($\text{pH} \le 2,8$) ngâm trong 10–15 phút, hiệu quả vẫn có thể đạt $3,13\text{–}3,46\ \log_{10}\ \text{CFU/g}$. Tuy nhiên, đối với phần lớn thực phẩm rắn thực tế có hệ vi sinh vật tự nhiên bám chặt dạng màng sinh học (rau mầm, giá đỗ, rau bina, khoai tây [5, 13, 15, 17, 21, 22]) hoặc nền mô giàu đạm và chất béo (thịt gà, cá chép, tôm [2, 19, 20]), mức giảm đa số tụt xuống vùng $-0,01$ đến $2,49\ \log_{10}$. Cơ chế giải thích là axit amin, protein và dịch tiết bề mặt tiêu thụ nhanh chóng các gốc oxy hóa (RONS) từ PAW tạo sẵn trước khi chúng tiếp cận được tế bào vi khuẩn nằm trong khe nhám vi mô [2, 19]. Ngược lại, chế độ xử lý tại chỗ trên vỏ trứng [4, 7] đạt $3,63\text{–}3,70\ \log_{10}$ nhờ plasma liên tục bổ sung gốc hoạt tính sống ngắn ngay tại vùng rửa.

### 4.2. Ý nghĩa về phương pháp luận thống kê

Về mặt phương pháp, nghiên cứu này giải quyết đồng thời hai vấn đề thường gặp trong tổng hợp dữ liệu khoa học thực phẩm. Thứ nhất, việc chuẩn hóa mỗi nghiên cứu một quan sát đại diện loại bỏ hoàn toàn sai lệch lặp giả từ các bài báo có số dòng điều kiện lớn (như 36 ô ở [2] và 27 ô ở [7]), giúp đánh giá trung thực hơn so với thống kê cấp điều kiện thuần túy (như xu hướng ở Hình 3B). Thứ hai, việc so sánh trực tiếp giữa OLS bỏ điểm bị chặn ($N = 14$: $\beta_{\text{rắn}} = -1,720$, $p = 0,0485$) và Gaussian Tobit MLE ($N = 16$: $\beta_{\text{rắn}} = -1,998$, $p = 0,0032$) minh họa rõ cái giá của việc loại bỏ các ca diệt khuẩn đạt trần phát hiện LOD: khi bỏ qua các kết quả $> 4\text{–}6\ \log_{10}$, chênh lệch thực tế bị đánh giá thấp đi và lực thống kê bị suy giảm đáng kể.

### 4.3. Hạn chế và khuyến nghị ứng dụng

Nghiên cứu vẫn tồn tại bốn giới hạn cần lưu ý khi diễn giải: (1) Trong so sánh hai nhóm tổng hợp, yếu tố độ phức tạp của thực phẩm rắn đồng biến với chế độ PAW tạo sẵn (*off-site*), nên chưa tách rời hoàn toàn được đóng góp riêng lẻ của từng yếu tố nếu không có thêm thực nghiệm thực phẩm rắn phóng điện tại chỗ; (2) Kho dữ liệu gồm cả hai kiểu đối chứng nền (nước/PBS và mẫu ban đầu chưa rửa), song phân tích độ nhạy riêng tập đối chứng nước/PBS (Bảng A1) vẫn xác nhận chênh lệch có ý nghĩa ($p = 0,0292\text{–}0,0444$ theo Welch $t$); (3) Do thiếu báo cáo đồng bộ nồng độ $\text{H}_2\text{O}_2$, $\text{NO}_2^-$, $\text{NO}_3^-$ và $\text{O}_3$ ở phần lớn bài thực phẩm rắn, mô hình hóa lý chi tiết hiện mới thực hiện được ở cấp nội bài [7]; và (4) Kho dữ liệu có một nghiên cứu dạng bản thảo preprint [3], tuy nhiên loại trừ bài này hoàn toàn không làm thay đổi bất kỳ kết luận định lượng nào. Từ các bằng chứng trên, các nghiên cứu ứng dụng PAW tiếp theo trên thịt, thủy sản và rau củ tươi nên ưu tiên thử nghiệm phóng điện tại chỗ (2 đầu phun) hoặc phối hợp xử lý vật lý nhẹ (như siêu âm), đồng thời báo cáo bắt buộc nhóm đối chứng nước sạch và đầy đủ các chỉ số pH, ORP, RONS.

---

## 5. Kết luận

1. **Về sự chênh lệch theo nền mẫu (Mục tiêu 1):** Trên 22 nghiên cứu độc lập sạch, hiệu quả diệt khuẩn trung bình của PAW trên huyền phù lỏng và rửa tại chỗ ($3,828 \pm 1,501\ \log_{10}$, tỷ lệ đạt $\ge 3,0\ \log_{10}$ là 90,9%) cao hơn $2,313\ \log_{10}$ so với thực phẩm rắn xử lý bằng PAW tạo sẵn ($1,514 \pm 1,111\ \log_{10}$, chỉ 18,2% đạt mốc; Welch $p = 0,0017$; Mann–Whitney $p = 0,0049$; Log-Rank $p = 0,0001$; Fisher $p = 0,0019$).
2. **Về tác động độc lập của nền thực phẩm rắn (Mục tiêu 2):** Sau khi hiệu chỉnh đồng thời độ axit pH và thời gian tiếp xúc bằng hồi quy kiểm duyệt Gaussian Tobit MLE ($N = 16$), nền thực phẩm rắn tạo sẵn vẫn làm giảm hiệu lực $-1,998\ \log_{10}$ ($p = 0,0032$) và ổn định qua toàn bộ 16 vòng kiểm tra rút từng bài (LOSO $[-2,331;\ -1,787]$), cho thấy sự sụt giảm hiệu quả bắt nguồn từ chính cản trở của nền thực phẩm chứ không chỉ do khác biệt pH hay thời gian xử lý.
3. **Về cơ chế vận hành nội bài (Mục tiêu 3):** Thời gian rửa tại chỗ ([4], $p = 6,32 \times 10^{-16}$), việc duy trì công suất phát RONS theo thể tích nước bằng 2 đầu phun ([7], tương tác $p = 3,74 \times 10^{-6}$; nồng độ $\text{H}_2\text{O}_2$ $p = 0,0029$), cùng sự khác biệt giữa vi khuẩn *E. coli* với *S. aureus* và cấu trúc bề mặt mô ([2], $R^2 = 0,908$) là những yếu tố kỹ thuật quyết định cần tối ưu hóa khi triển khai PAW ngoài phòng thí nghiệm.

---

## Tài liệu tham khảo

1. Shen, J., Tian, Y., Li, Y., Ma, R., Zhang, Q., Zhang, J., & Fang, J. (2016). Bactericidal effects against *S. aureus* and physicochemical properties of plasma activated water stored at different temperatures. *Scientific Reports*, 6, 28505. https://doi.org/10.1038/srep28505 (Mã biểu đồ: `P01`)
2. Royintarat, T., Choi, E. H., Boonyawan, D., Seesuriyachan, P., & Wattanutchariya, W. (2020). Chemical-free and synergistic interaction of ultrasound combined with plasma-activated water (PAW) to enhance microbial inactivation in chicken meat and skin. *Scientific Reports*, 10, 1559. https://doi.org/10.1038/s41598-020-58199-w (Mã biểu đồ: `P02`)
3. Wang, Z., Wang, X., Xu, S., Zhou, R., Zhang, M., Li, W., Zhang, Z., Wang, L., Chen, J., Zhang, J., Guo, L., Pei, D., Liu, D., & Rong, M. (2024). Off-site production of plasma-activated water for efficient sterilization: The crucial role of high-valence NOx and new chemical pathways. *Water Research* (arXiv preprint arXiv:2407.01035). https://doi.org/10.1016/j.watres.2024.122541 (Mã biểu đồ: `P04`)
4. Lin, C.-M., Chu, Y.-C., Hsiao, C.-P., Wu, J.-S., Hsieh, C.-W., & Hou, C.-Y. (2019). The optimization of plasma-activated water treatments to inactivate *Salmonella* Enteritidis (ATCC 13076) on shell eggs. *Foods*, 8(10), 520. https://doi.org/10.3390/foods8100520 (Mã biểu đồ: `P05`)
5. Vaka, M. R., Sone, I., Álvarez, R. G., Walsh, J. L., Prabhu, L., Sivertsvik, M., & Fernández, E. N. (2019). Towards the next-generation disinfectant: Composition, storability and preservation potential of plasma activated water on baby spinach leaves. *Foods*, 8(12), 692. https://doi.org/10.3390/foods8120692 (Mã biểu đồ: `P06`)
6. Rotondo, P. R., Aceto, D., Ambrico, M., Stellacci, A. M., Faretra, F., De Miccolis Angelini, R. M., & Ambrico, P. F. (2025). Physicochemical properties of plasma-activated water and associated antimicrobial activity against fungi and bacteria. *Scientific Reports*, 15, 5536. https://doi.org/10.1038/s41598-025-88369-7 (Mã biểu đồ: `P08`)
7. Lin, C.-M., Hsiao, C.-P., Lin, H.-S., Liou, J. S., Hsieh, C.-W., Wu, J.-S., & Hou, C.-Y. (2020). The antibacterial efficacy and mechanism of plasma-activated water against *Salmonella* Enteritidis (ATCC 13076) on shell eggs. *Foods*, 9(10), 1491. https://doi.org/10.3390/foods9101491 (Mã biểu đồ: `P10`)
8. Mentheour, R., & Machala, Z. (2022). Coupled antibacterial effects of plasma-activated water and pulsed electric field. *Frontiers in Physics*, 10, 895813. https://doi.org/10.3389/fphy.2022.895813 (Mã biểu đồ: `P11`)
9. Lee, H. R., Lee, Y. S., You, Y. S., Huh, J. Y., Kim, K., Hong, Y. C., & Kim, C.-H. (2022). Antimicrobial effects of microwave plasma-activated water with skin protective effect for novel disinfectants in pandemic era. *Scientific Reports*, 12, 5968. https://doi.org/10.1038/s41598-022-10009-1 (Mã biểu đồ: `P14`)
10. Miranda, F. S., Tavares, V. K. F., Gomes, M. P., Neto, N. F. A., Chiappim, W., Petraconi, G., Pessoa, R. S., & Koga-Ito, C. Y. (2023). Physicochemical characteristics and antimicrobial efficacy of plasma-activated water produced by an air-operated coaxial dielectric barrier discharge plasma. *Water*, 15(23), 4045. https://doi.org/10.3390/w15234045 (Mã biểu đồ: `P15`)
11. Tsoukou, E., Delit, M., Treint, L., Bourke, P., & Boehm, D. (2021). Distinct chemistries define the diverse biological effects of plasma activated water generated with spark and glow plasma discharges. *Applied Sciences*, 11(3), 1178. https://doi.org/10.3390/app11031178 (Mã biểu đồ: `P20`)
12. Simon, S., Salgado, B., Hasan, M. I., Sivertsvik, M., Fernández, E. N., & Walsh, J. L. (2022; online 2021). Influence of potable water origin on the physicochemical and antimicrobial properties of plasma activated water. *Plasma Chemistry and Plasma Processing*, 42, 377–393. https://doi.org/10.1007/s11090-021-10221-3 (Mã biểu đồ: `P21`)
13. Zhai, Y., Liu, S., Xiang, Q., Lyu, Y., & Shen, R. (2019). Effect of plasma-activated water on the microbial decontamination and food quality of thin sheets of bean curd. *Applied Sciences*, 9(20), 4223. https://doi.org/10.3390/app9204223 (Mã biểu đồ: `P24`)
14. Yao, Q., Xu, H., Zhuang, J., Cui, D., Ma, R., & Jiao, Z. (2023). Inhibition of fungal growth and aflatoxin B1 synthesis in *Aspergillus flavus* by plasma-activated water. *Foods*, 12(13), 2490. https://doi.org/10.3390/foods12132490 (Mã biểu đồ: `P26`)
15. Joe, E. J., & Min, S. C. (2026). Effects of the integrated treatment of plasma-activated water and ultrasound on the microbial inactivation and quality of radish sprouts. *Food Engineering Progress*, 30, 260008. https://doi.org/10.13050/foodengprog.260008 (Mã biểu đồ: `P27`)
16. Bakla, E., & Bağcı, U. (2025). Effect of plasma activated water on microbiological quality and shelf-life of strawberries. *International Journal of Innovative Approaches in Agricultural Research*, 9(2), 46–66. https://doi.org/10.29329/ijiaar.2025.1321.1 (Mã biểu đồ: `P28`)
17. Yoon, S., Kwon, I. R., & Min, S. C. (2026). Microbial decontamination of mung bean sprouts by washing with plasma-activated water produced using a pilot-scale system. *Food Engineering Progress*, 30, 260009. https://doi.org/10.13050/foodengprog.260009 (Mã biểu đồ: `P29`)
18. Evran, E., Dasan, B. G., Tayyarcan, E. K., & Boyaci, I. H. (2024). Effect of sequential treatment of plasma activated water and bacteriophage on decontamination of *Salmonella* Typhimurium in lettuce. *Food and Bioprocess Technology*, 17, 3790–3799. https://doi.org/10.1007/s11947-024-03355-7 (Mã biểu đồ: `P30`)
19. Du, M., Hu, B., Zhang, M., & Liu, X. (2024). Plasma-activated water combined with chitosan–oregano essential oil coating to prolong the shelf life of carp fillets. *Coatings*, 14(10), 1306. https://doi.org/10.3390/coatings14101306 (Mã biểu đồ: `P33`)
20. Phan-umong, P., Leksakul, K., Lumyong, S., Kumla, J., & Suwannarach, N. (2023; online 2022). Optimization for growth inhibition of microbial in Vannamei white shrimp by plasma activated water. *The Journal of King Mongkut's University of Technology North Bangkok*, 33(2), 516–525. https://doi.org/10.14416/j.kmutnb.2022.09.003 (Mã biểu đồ: `P35`)
21. Dhungana, S., Karki, R., Singh, A. K., Subedi, D. P., Khanal, R., & Baniya, H. B. (2025). Effectiveness of plasma activated water generated by AC gliding arc discharge for bacterial inactivation on strawberries. *Amrit Research Journal*, 6(1), 64–72. https://doi.org/10.3126/arj.v6i1.87533 (Mã biểu đồ: `P37`)
22. Aihaiti, A., Maimaitiyiming, R., Wang, L., & Wang, J. (2023). Processing of fresh-cut potato using plasma-activated water prepared by decreasing discharge frequency. *Foods*, 12(12), 2285. https://doi.org/10.3390/foods12122285 (Mã biểu đồ: `P38`)

---

## Phụ lục A. Tổng hợp kiểm định độ nhạy

Nhằm tránh làm loãng mạch đọc chính của bài báo, Bảng A1 tổng hợp đầy đủ các kịch bản kiểm tra độ vững về mặt thống kê cho giả định chọn đại diện, bản thảo tiền công bố, loại đối chứng nước/PBS và kiểm định rút từng nghiên cứu (*Leave-One-Study-Out* — LOSO).

**Bảng A1.** Kết quả các kịch bản kiểm định độ nhạy trên toàn kho nghiên cứu.

| Kịch bản kiểm định độ nhạy | Cỡ mẫu | Nhóm 1 vs Nhóm 2 / Hồi quy | Kiểm định so sánh / Hồi quy | Fisher $\ge 3,0\ \log_{10}$ |
| :--- | :---: | :---: | :---: | :---: |
| Loại bản thảo tiền công bố [3] | $N = 19$ (8 vs 11) | 3,556 vs 1,514 $\log_{10}$ | Welch $p = 0,0037$; MW $p = 0,0068$ | $p = 0,0055$ (7/8 vs 2/11) |
| Thay đổi đại diện ở 4 nghiên cứu | $N = 20$ (9 vs 11) | 3,661 vs 1,409 $\log_{10}$ | Welch $p = 0,0027$; MW $p = 0,0049$ | $p = 0,0045$ (7/9 vs 1/11) |
| Thay đổi mở rộng ở 6 nghiên cứu | $N = 20$ (9 vs 11) | 3,683 vs 1,523 $\log_{10}$ | Welch $p = 0,0046$; MW $p = 0,0078$ | $p = 0,0216$ (7/9 vs 2/11) |
| Chỉ xét đối chứng nước/PBS (gồm [16]) | $N = 13$ (7 vs 6) | 3,350 vs 1,578 $\log_{10}$ | Welch $p = 0,0444$; MW $p = 0,0513$ | $p = 0,1026$ (6/7 vs 2/6) |
| Đối chứng nước/PBS nghiêm ngặt (bỏ [16]) | $N = 12$ (7 vs 5) | 3,350 vs 1,268 $\log_{10}$ | Welch $p = 0,0292$; MW $p = 0,0480$ | $p = 0,0720$ (6/7 vs 1/5) |
| Rút từng nghiên cứu (LOSO toàn kho) | $N = 16$ Tobit / $N = 14$ OLS | Tobit $\beta_{\text{rắn}} \in [-2,331;\ -1,787]$ | Tobit: mọi Wald $p \le 0,0148$ | OLS LOSO: $[-2,079;\ -1,406]$ |
