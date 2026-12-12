# BIỂU MẪU 01: XÂY DỰNG CÂU HỎI LÂM SÀNG & Y SINH (`01_CLINICAL_QUESTION_TEMPLATE.md`)

**Tên đề tài:** Hiệu quả khử khuẩn của nước hoạt hóa plasma (PAW) trên thực phẩm rắn so với môi trường lỏng: Phân tích thứ cấp đa nghiên cứu và hồi quy kiểm duyệt từ 22 nghiên cứu thực nghiệm  
**Học phần:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh (*Biomedical Statistics and Data Science Foundations*) — Đại học Bách khoa Hà Nội (2026)  
**Giảng viên hướng dẫn:** TS. Trần Anh Vũ  
**Nhóm sinh viên thực hiện:**  
- Phạm Trường Giang — MSSV: `202414495`  
- Nguyễn Tiến Lộc — MSSV: `202414537`  

**Phiên bản tài liệu:** `v1.0.0` (Hoàn thiện trước giai đoạn kiểm định suy luận chính thức)

---

## 1. Bối cảnh Y sinh, Y tế Công cộng & Khoảng trống Tri thức (Background & Knowledge Gap)

### 1.1. Gánh nặng bệnh truyền qua thực phẩm và hạn chế của khử trùng bằng clo truyền thống
Các tác nhân vi sinh vật gây bệnh truyền qua thực phẩm (*foodborne pathogens*) — đặc biệt là *Salmonella enterica* (như *S.* Enteritidis, *S.* Typhimurium), *Escherichia coli* gây bệnh, *Staphylococcus aureus* và nấm mốc sinh độc tố vi nấm (*Aspergillus flavus* tổng hợp aflatoxin B1 gây ung thư gan) — tiếp tục là một trong những thách thức nghiêm trọng nhất đối với y tế công cộng toàn cầu, an toàn chuỗi cung ứng thực phẩm và kiểm soát nhiễm khuẩn dinh dưỡng tại bệnh viện. Trong chế biến thịt gia cầm, thủy sản, trứng vỏ và rau quả ăn sống (*ready-to-eat fresh produce*), khâu rửa khử nhiễm bề mặt đóng vai trò hàng rào kiểm soát tới hạn (Critical Control Point — CCP) nhằm cắt đứt đường lây nhiễm chéo trước khi thực phẩm tới tay người tiêu dùng hoặc bệnh nhân suy giảm miễn dịch.

Trong nhiều thập kỷ, dung dịch chứa clo (như natri hypoclorit $\text{NaOCl}$ nồng độ $50\text{–}200\text{ ppm}$) là chất sát khuẩn công nghiệp phổ biến nhất nhờ chi phí thấp. Tuy nhiên, dưới góc nhìn độc chất học y sinh và sức khỏe môi trường, clo bộc lộ ba hạn chế cốt lõi:
1. **Hình thành phụ phẩm khử trùng gây độc và sinh ung thư (Disinfection By-Products — DBPs):** Khi tiếp xúc với chất hữu cơ hòa tan trên bề mặt thịt, cá và rau củ, clo phản ứng nhanh tạo ra trihalomethanes (THMs), axit haloacetic (HAAs) và chloramines — các hợp chất có độc tính tế bào, gây đột biến gen và tăng nguy cơ ung thư đường tiêu hóa, tiết niệu.
2. **Rủi ro sức khỏe nghề nghiệp và ăn mòn thiết bị:** Khí clo bay hơi gây kích ứng niêm mạc hô hấp cho công nhân vận hành, đồng thời ăn mòn thép không gỉ trong dây chuyền chế biến và để lại mùi tồn dư làm giảm chất lượng cảm quan.
3. **Suy giảm hiệu lực nhanh khi gặp tải hữu cơ cao:** Clo tự do bị trung hòa mạnh bởi protein và dịch tiết mô động vật, buộc nhà máy phải châm bù hóa chất liên tục.

### 1.2. Cơ chế lý – hóa – sinh của Nước hoạt hóa Plasma phi nhiệt (Non-thermal PAW)
Nước hoạt hóa plasma (*Plasma-Activated Water — PAW*) nổi lên như một công nghệ khử nhiễm phi nhiệt (*non-thermal decontamination*) xanh, không dư lượng clo. PAW được điều chế bằng cách phóng điện plasma lạnh ở áp suất khí quyển — thông qua đầu phun tia plasma (*Atmospheric Pressure Plasma Jet — APPJ*), phóng điện rào cản điện môi (*Dielectric Barrier Discharge — DBD*), hồ quang trượt (*Gliding Arc*), tia lửa điện (*Spark/Glow discharge*) hoặc plasma vi sóng (*Microwave plasma*) — tiếp xúc trực tiếp ngay trên hoặc bên trong nước tinh khiết/nước sạch.

Quá trình truyền khối tại mặt phân cách pha khí – lỏng làm biến đổi sâu sắc trạng thái lý hóa của nước:
- **Axit hóa mạnh và tăng thế oxy hóa – khử:** Độ axit của nước giảm nhanh xuống vùng $\text{pH} \approx 2,0\text{–}3,5$ đi kèm thế oxy hóa – khử ($\text{ORP}$) vọt lên ngưỡng $400\text{–}650\text{ mV}$.
- **Tạo hỗn hợp các gốc oxy và nitơ hoạt tính (Reactive Oxygen and Nitrogen Species — RONS):** Bao gồm cả nhóm gốc sống dài (*long-lived species*: hydro peroxit $\text{H}_2\text{O}_2$, nitrit $\text{NO}_2^-$, nitrat $\text{NO}_3^-$) và nhóm gốc sống ngắn có hoạt tính oxy hóa cực mạnh (*short-lived species*: gốc hydroxyl $\cdot\text{OH}$, ozon hòa tan $\text{O}_3$, axit peroxynitrous / peroxynitrite $\text{ONOOH}/\text{ONOO}^-$ hình thành từ phản ứng cộng hợp giữa $\text{H}_2\text{O}_2$ và $\text{NO}_2^-$ trong môi trường axit nhẹ).
- **Cơ chế bất hoạt vi sinh vật đa đích:** Trong vi sinh y sinh và thực phẩm, mật độ vi sinh vật ban đầu thường ở bậc $10^5\text{–}10^7\text{ CFU/mL}$ (hoặc $\text{CFU/g}$), do đó hiệu lực diệt khuẩn được đo trên thang logarit cơ số 10 ($\log_{10}\text{ CFU}$): giảm $1,0\ \log_{10}$ tương ứng diệt $90\%$ vi khuẩn; $2,0\ \log_{10}$ diệt $99\%$; **ngưỡng thực tiễn $\ge 3,0\ \log_{10}$ tương ứng diệt $\ge 99,9\%$**; và $6,0\ \log_{10}$ đạt mức tiệt khuẩn $99,9999\%$. Các gốc RONS trong môi trường $\text{pH}$ thấp gây peroxy hóa lớp màng kép phospholipid, phá vỡ vách peptidoglycan/lipopolysaccharide (LPS), làm rò rỉ nội bào và oxy hóa đứt gãy DNA/protein nội sinh mà không tạo cơ chế kháng thuốc đơn gen, trước khi tự phân rã thành các ion nitrat/nước vô hại.

Về chế độ vận hành kỹ thuật, PAW được triển khai theo hai phương thức:
1. **Xử lý tại chỗ (*In-situ / On-site plasma-liquid washing*):** Bật nguồn phóng điện plasma liên tục ngay trong bể rửa chứa mẫu vật, giúp liên tục tái cấp các gốc hoạt tính đời sống ngắn ($\cdot\text{OH}, \text{ONOOH}, \text{O}_3$) ngay tại bề mặt tiếp xúc.
2. **Xử lý bằng PAW tạo sẵn (*Off-site / Pre-generated PAW*):** Hoạt hóa nước thành dung dịch PAW trong bình chứa trước, sau đó mới chuyển sang bể ngâm/rửa thực phẩm rắn (lúc này thành phần chủ yếu còn lại là các gốc bền $\text{H}_2\text{O}_2, \text{NO}_2^-, \text{NO}_3^-$ và môi trường axit).

### 1.3. Nghịch lý Nền mẫu Lỏng vs. Thực phẩm Rắn và Ba Khoảng trống Phương pháp luận
Mặc dù hàng loạt bài báo thực nghiệm khẳng định PAW có tiềm năng diệt khuẩn vượt trội, tổng quan dữ liệu công bố giai đoạn 2016–2026 phơi bày một **nghịch lý thực nghiệm gay gắt**:
- Trong **ống nghiệm chứa huyền phù vi khuẩn lỏng tự do** hoặc khi **rửa vỏ trứng trơn ngay tại bể phóng điện (*in-situ*)**, PAW thường xuyên đạt hiệu lực khử nhiễm từ $3,0$ đến trên $6,0\ \log_{10}\text{ CFU}$ (thậm chí diệt sạch hoàn toàn dưới ngưỡng phát hiện đếm khuẩn lạc).
- Ngược lại, khi đưa **PAW tạo sẵn (*off-site*)** vào ngâm rửa **thực phẩm rắn ngoài đời thực** — như thịt và da gà, phi-lê cá chép, tôm thẻ chân trắng, lá rau bina, váng đậu, rau mầm củ cải, giá đỗ hay khoai tây cắt tươi — mức giảm vi sinh vật sụt giảm đột ngột xuống chỉ còn quanh **$-0,01$ đến $2,49\ \log_{10}\text{ CFU/g}$**, hoàn toàn không chạm tới mốc khử nhiễm chuẩn $3,0\ \log_{10}$ (ngoại trừ một số ít thí nghiệm gây nhiễm vi khuẩn thuần chủng lên bề mặt quả/lá trơn rửa bằng PAW rất axit $\text{pH} \le 2,8$).

Về mặt sinh hóa, giả thuyết cơ chế đặt ra là các đại phân tử hữu cơ trên thực phẩm rắn (protein, axit amin tự do, dịch tiết mô cơ, lipid) đóng vai trò "chất dập tắt gốc tự do" (*RONS scavengers*), tiêu thụ cạn kiệt $\text{H}_2\text{O}_2$, $\text{ONOOH}$ và $\text{O}_3$ của PAW tạo sẵn trước khi chúng xuyên qua được các khe nhám vi địa hình (*micro-crevices*), lỗ khí khổng hoặc lớp màng sinh học (*biofilm*) tự nhiên. Tuy nhiên, việc lượng hóa chính xác mức suy giảm này bằng thống kê y sinh từ y văn hiện hành đang vấp phải **ba lỗ hổng phương pháp luận nghiêm trọng**:
1. **Sai lệch do lặp giả (*Pseudoreplication*):** Một nghiên cứu thiết kế yếu tố (ví dụ 36 ô thí nghiệm trên thịt gà hoặc 27 cấu hình trên vỏ trứng) đóng góp hàng chục dòng dữ liệu, trong khi nghiên cứu khác chỉ đóng góp 1–2 dòng. Nếu gộp chung toàn bộ 120 dòng điều kiện vào một kiểm định $t$-test hoặc bảng chéo như các quan sát độc lập, cỡ mẫu bị thổi phồng giả tạo, phương sai bị đánh giá thấp và $p$-value bị bóp méo theo hướng dương tính giả.
2. **Cắt cụt hoặc gán cứng sai lệch dữ liệu bị chặn ngưỡng phát hiện (*Right-Censored Limit of Detection — LOD*):** Những thí nghiệm PAW hiệu lực cao nhất trong môi trường lỏng tiêu diệt toàn bộ khuẩn lạc trên đĩa thạch, nên tác giả chỉ có thể báo cáo cận dưới dạng bất đẳng thức (như $\ge 4,0\ \log_{10}$ hoặc $> 6,0\ \log_{10}$). Nếu loại bỏ các nghiên cứu này khỏi phân tích hồi quy thông thường (OLS), nhóm lỏng mất đi các quan sát mạnh nhất gây **thiên kiến cắt cụt (*truncation bias*)** làm thu hẹp chênh lệch thực; ngược lại, nếu gán cứng cận LOD như giá trị chính xác thì phương sai bị biến dạng.
3. **Nhiễu đồng thời của độ axit ($\text{pH}$) và thời gian tiếp xúc ở cấp nghiên cứu độc lập:** Chưa có mô hình hồi quy kiểm duyệt đa biến cấp nghiên cứu độc lập ($1\text{ bài} = 1\text{ đơn vị phân tích}$) nào kiểm định xem liệu sự sụt giảm hiệu quả trên thực phẩm rắn là hệ quả nội tại của nền thực phẩm rắn tạo sẵn, hay chỉ là nhiễu giả tạo do các nghiên cứu thực phẩm rắn dùng PAW ít axit hơn (pH cao hơn) hoặc thời gian ngâm rửa ngắn hơn.

```mermaid
flowchart LR
    A["Phóng điện Plasma lạnh<br/>(APPJ / DBD / Gliding Arc / Spark)"] --> B["PAW: pH 2,0-3,5 | ORP cao<br/>RONS ngắn hạn & dài hạn"]
    B --> C1["Nhóm 1: Huyền phù lỏng / Rửa tại chỗ<br/>Ít cản hữu cơ hoặc cấp RONS liên tục"]
    B --> C2["Nhóm 2: Thực phẩm rắn (PAW tạo sẵn)<br/>Protein/lipid dập tắt RONS + khe nhám/biofilm"]
    C1 --> D1["Hiệu lực cao: 3,0 đến >6,0 log10 CFU<br/>(Xuất hiện dữ liệu bị chặn phải LOD)"]
    C2 --> D2["Hiệu lực suy giảm: -0,01 đến 2,49 log10 CFU/g<br/>(Trừ nông sản trơn gây nhiễm pH <= 2,8)"]
    D1 --> E["Mô hình thống kê 2 tầng:<br/>Chống lặp giả (N=22) + Log-Rank + Tobit MLE (N=16)"]
    D2 --> E
```

---

## 2. Phân tích Các bên Liên quan (Stakeholders Analysis)

Kết quả định lượng của nghiên cứu tác động trực tiếp tới 4 nhóm đối tượng thụ hưởng và ra quyết định trong chuỗi an toàn vi sinh y sinh – thực phẩm:

| Nhóm bên liên quan (Stakeholder) | Vai trò chuyên môn | Nhu cầu bằng chứng từ nghiên cứu | Rủi ro thực tiễn nếu thiếu phân tích định lượng chuẩn |
| :--- | :--- | :--- | :--- |
| **1. Cơ quan Quản lý An toàn Thực phẩm & Y tế Công cộng** *(Cục ATTP – Bộ Y tế, cơ quan thẩm định HACCP, FDA/EFSA)* | Ban hành quy chuẩn kỹ thuật quốc gia về chất hỗ trợ chế biến/khử trùng phi nhiệt thay thế clo và giám sát dịch tễ bệnh truyền qua thực phẩm. | Cần biết xác suất thực tế PAW đạt ngưỡng an toàn vi sinh $\ge 3,0\ \log_{10}$ ($99,9\%$) trên từng nền thực phẩm (thịt, cá, nông sản) có kèm khoảng tin cậy $95\%$. | Phê duyệt quy trình rửa PAW tạo sẵn đại trà dựa trên báo cáo ống nghiệm, dẫn tới thực phẩm xuất xưởng vẫn mang tải lượng *Salmonella* / *E. coli* vượt ngưỡng gây dịch. |
| **2. Phòng Thí nghiệm Vi sinh Lâm sàng & Kiểm nghiệm Thực phẩm** *(Clinical & Food Microbiology Labs)* | Thiết lập giao thức thử nghiệm thách thức vi sinh (*microbial challenge tests*), nuôi cấy đếm khuẩn lạc ($\text{CFU/mL}$, $\text{CFU/g}$) và xác nhận giới hạn phát hiện (LOD). | Cần chuẩn hóa việc tách đối chứng rửa nước vô trùng/PBS khỏi mẫu chưa rửa, cách báo cáo giá trị dưới ngưỡng đếm khuẩn lạc (`ND` / cận LOD) và đồng bộ đo RONS. | Báo cáo thiếu đối chứng nước nền làm lẫn hiệu ứng trôi cơ học với diệt khuẩn hóa học; gán `ND = 0` hoặc loại bỏ mẫu vượt trần LOD làm sai lệch tổng hợp y văn. |
| **3. Kỹ sư Thiết kế Thiết bị Plasma Y sinh & Công nghiệp** *(Biomedical & Plasma Device Engineers)* | Thiết kế buồng phản ứng plasma lạnh, cấu hình đầu phun (jets), công suất điện, lưu lượng khí và thể tích bồn xử lý. | Cần định lượng tương tác giữa **số đầu phun $\times$ thể tích nước**, vai trò nồng độ $\text{H}_2\text{O}_2$, $\text{ORP}$ và sự khác biệt giữa phóng điện tại chỗ (*in-situ*) với tạo sẵn (*off-site*). | Thiết kế bồn rửa quy mô lớn ($1000\text{ mL}$ đến hàng chục lít) chỉ dùng 1 đầu phun hoặc dùng bình PAW tạo sẵn lưu trữ lâu, làm hiệu lực tụt về gần $0\ \log_{10}$. |
| **4. Đơn vị Chế biến Thực phẩm, Bếp ăn Bệnh viện & Người tiêu dùng** *(Food Processors & Healthcare Catering)* | Vận hành dây chuyền sơ chế thịt gia cầm, thủy sản, trứng vỏ, rau ăn sống phục vụ cộng đồng và suất ăn bệnh lý. | Cần hướng dẫn vận hành thực tiễn theo đúng đặc tính mô (da thô vs cơ thịt, nông sản trơn vs rau mầm tự nhiên) và thời gian tiếp xúc tối thiểu. | Kỳ vọng sai lầm rằng ngâm thịt gà hoặc cá phi-lê vào nước PAW tạo sẵn sẽ "tiệt trùng" như nước clo đậm đặc, gây mất an toàn vệ sinh thực phẩm. |

---

## 3. Khung Cấu trúc Câu hỏi Nghiên cứu (PECO / PICO Framework)

Vì dự án kết hợp **Tầng 1 — Phân tích thứ cấp quan sát đa nghiên cứu** trên 22 công bố độc lập (phù hợp với khung **PECO**: *Population – Exposure – Comparator – Outcome*) và **Tầng 2 — Tái phân tích thiết kế thực nghiệm can thiệp có đối chứng nội bài** (phù hợp với khung **PICO**: *Population – Intervention – Comparator – Outcome*), cấu trúc câu hỏi nghiên cứu được chuẩn hóa toàn diện trên cả hai khung như sau:

| Thành phần PECO / PICO | Định nghĩa Y sinh / Vi sinh Thực phẩm trong Dự án | Cấp độ Đo lường & Đơn vị Phân tích |
| :--- | :--- | :--- |
| **P — Population / Matrix**<br/>*(Quần thể vi sinh & Nền mẫu)* | Quần thể vi sinh vật đích gồm vi khuẩn Gram âm (*E. coli*, *Salmonella* Enteritidis, *S.* Typhimurium, *Xanthomonas campestris*), vi khuẩn Gram dương (*Staphylococcus aureus*), bào tử nấm độc (*Aspergillus flavus*) và hệ vi sinh vật tự nhiên (tổng khuẩn hiếu khí APC, nấm men/mốc) được thử nghiệm với **nhánh PAW vật lý đơn thuần** (không trộn siêu âm, PEF, màng phủ, nano bạc hay đệm kiềm TRIS) trong **22 nghiên cứu thực nghiệm độc lập** (120 dòng điều kiện sạch, công bố Open Access giai đoạn 2016–2026). | - **Tầng 1 (Chống lặp giả):** $N = 22$ nghiên cứu độc lập ($1\text{ đại diện chuẩn/bài}$); $N = 20$ bài có giá trị điểm không bị chặn LOD; $N = 16$ bài đủ đồng thời $\text{pH}$ và thời gian tiếp xúc.<br/>- **Tầng 2 (Nội bài):** `P02` ($36\text{ ô sạch}$, $18\text{ khối } L_9$), `P10` ($24\text{ ô giai thừa}$, $15\text{ ô lý hóa 2-jet}$), `P05` ($4\text{ mốc thời gian}$, $8\text{ ô lưu trữ}$). |
| **E / I — Exposure / Intervention**<br/>*(Biến phơi nhiễm / Can thiệp)* | **1. Tầng phơi nhiễm chính cấp nghiên cứu:** Xử lý trên **nền thực phẩm rắn bằng PAW tạo sẵn (*Solid food + Off-site pre-generated PAW*, $n = 11$)** gồm mô động vật giàu đạm/lipid (thịt gà `P02`, cá chép `P33`, tôm thẻ `P35`), nông sản mang vi sinh tự nhiên (rau bina `P06`, váng đậu `P24`, mầm củ cải `P27`, giá đỗ `P29`, dâu tây `P37`, khoai tây cắt `P38`) và nông sản bề mặt trơn gây nhiễm (`P28`, `P30`).<br/>**2. Đồng biến lý hóa & vận hành hiệu chỉnh:** Độ axit của PAW ($\text{pH}$, thang đo liên tục $2,0\text{–}4,1$ ở tập hồi quy) và thời gian tiếp xúc khử nhiễm ($t$, tính bằng phút).<br/>**3. Nhân tố can thiệp nội bài:** Số đầu phun plasma ($1\text{ vs } 2\text{ jets}$) $\times$ thể tích nước ($250\text{–}1000\text{ mL}$), nồng độ $\text{H}_2\text{O}_2, \text{O}_3\ (\text{mg/L})$, $\text{ORP}\ (\text{mV})$, thời gian rửa tại chỗ ($30\text{–}120\text{ s}$), nhiệt độ ($^\circ\text{C}$), độ dày mô ($\text{mm}$), loại mô (da thô vs cơ) và loài vi khuẩn (*E. coli* vs *S. aureus*). | - Biến nhị phân nhóm nền mẫu (Thực phẩm rắn off-site vs Huyền phù/Tại chỗ).<br/>- Biến phân loại 3 tầng (Huyền phù lỏng $n=9$ [7 không chặn + 2 chặn LOD], Vỏ trứng tại chỗ $n=2$, Thực phẩm rắn off-site $n=11$).<br/>- Biến liên tục: $\text{pH}$, thời gian (phút), $\text{H}_2\text{O}_2\ (\text{mg/L})$, $\text{ORP}\ (\text{mV})$. |
| **C — Comparator**<br/>*(Nhóm đối chứng tham chiếu)* | **1. Đối chứng cấp nghiên cứu (Mục tiêu 1 & 2):** Nhóm **Huyền phù vi khuẩn lỏng tự do hoặc rửa bề mặt vỏ trứng trơn trực tiếp tại buồng phóng điện (*Liquid suspension / In-situ washing*, $n = 11$; gồm $n = 9$ không bị chặn LOD và $n = 2$ vượt trần LOD)** — đại diện cho môi trường ít cản trở hữu cơ hoặc được cấp bù liên tục gốc RONS sống ngắn.<br/>**2. Đối chứng nền thực nghiệm trong từng bài:** Mẫu rửa bằng nước cất vô trùng / dung dịch đệm PBS cùng thời gian (ưu tiên chuẩn hóa để tách hiệu ứng cuốn trôi cơ học) hoặc mẫu ban đầu chưa rửa (được kiểm soát chặt qua phân tích độ nhạy tách riêng tập đối chứng nước/PBS: $7\text{ vs }6$ và $7\text{ vs }5$). | - Nhóm tham chiếu chuẩn trong kiểm định 2 nhóm và hồi quy Tobit/OLS ($\text{Nhóm 1} = 0$, $\text{Nhóm 2 Rắn off-site} = 1$).<br/>- Phân tầng biến loại đối chứng nền (`vs_water_pbs` vs `vs_untreated`). |
| **O — Outcomes**<br/>*(Hệ thống 3 biến kết cục)* | **1. Kết cục liên tục chính ($Y$):** Mức suy giảm mật độ vi sinh vật trên thang logarit cơ số 10 ($\Delta \log_{10}\text{ CFU/mL}$ hoặc $\Delta \log_{10}\text{ CFU/g}$), phản ánh trực tiếp số bậc độ lớn vi sinh bị bất hoạt.<br/>**2. Kết cục kiểm duyệt phải tại ngưỡng phát hiện ($Y_{\text{obs}}, \delta$):** Cặp dữ liệu thời gian/mức độ sống còn vượt ngưỡng, với chỉ báo quan sát chính xác $\delta = 1$ ($N = 20$) và chỉ báo bị chặn phải $\delta = 0$ cho các nghiên cứu đạt tiệt khuẩn vượt giới hạn đếm khuẩn lạc LOD (`P15` $\ge 4,0\ \log_{10}$; `P21` $> 6,0\ \log_{10}$).<br/>**3. Kết cục nhị phân thực hành an toàn vi sinh:** Đạt mốc khử nhiễm thực tiễn tốt **$\ge 3,0\ \log_{10}\text{ CFU}$** (diệt $\ge 99,9\%$ vi sinh vật; mã hóa $1 = \text{Đạt}$, $0 = \text{Không đạt}$). | - Liên tục: $\log_{10}\text{ CFU}$ (khoảng quan sát $[-0,010;\ 6,000]$, cận phải $>6,000$).<br/>- Kiểm duyệt phải: $(Y_{\text{obs}}, \delta \in \{0,1\})$ trên $N = 22$ và $N = 16$.<br/>- Nhị phân: Tỷ lệ $\%$ đạt $\ge 3,0\ \log_{10}$ trên toàn bộ $N = 22$ (hợp lệ tuyệt đối cho cả 2 bài vượt trần LOD $\ge 4,0$ và $> 6,0$). |

### Phát biểu Câu hỏi Nghiên cứu Trung tâm & Ba Câu hỏi Chuyên biệt
> **Câu hỏi nghiên cứu trung tâm:**  
> *"Trên các nghiên cứu thực nghiệm độc lập sử dụng nước hoạt hóa plasma (PAW) đơn thuần giai đoạn 2016–2026, việc áp dụng PAW tạo sẵn lên nền thực phẩm rắn làm suy giảm hiệu lực bất hoạt vi sinh vật ($\Delta \log_{10}\text{ CFU}$ và tỷ lệ đạt mốc $\ge 3,0\ \log_{10}$) bao nhiêu bậc độ lớn so với môi trường huyền phù lỏng/rửa tại chỗ, và mức suy giảm này có còn giữ ý nghĩa thống kê độc lập sau khi kiểm soát đồng thời độ axit ($\text{pH}$), thời gian tiếp xúc cũng như hiện tượng dữ liệu bị chặn phải tại ngưỡng phát hiện (LOD) hay không?"*

Ba câu hỏi nghiên cứu chuyên biệt (Research Questions — RQs) gắn với kiến trúc phân tích hai tầng:
- **RQ1 (Phân hóa hiệu lực theo tầng nền mẫu & chế độ tiếp xúc — Tầng 1):** Chênh lệch mức giảm $\log_{10}\text{ CFU}$ trung bình/trung vị ($N = 20$), xác suất vượt ngưỡng khử nhiễm trên đường cong sống còn bị chặn phải ($N = 22$) và tỷ lệ đạt chuẩn khử nhiễm $\ge 3,0\ \log_{10}$ ($N = 22$) giữa nhóm Huyền phù lỏng/Tại chỗ và nhóm Thực phẩm rắn tạo sẵn lớn đến mức nào?
- **RQ2 (Tác động độc lập của nền thực phẩm rắn sau khi khử nhiễu $\text{pH}$, thời gian và thiên kiến cắt cụt LOD — Tầng 1 đa biến):** Khi giữ cố định $\text{pH}$ và thời gian tiếp xúc trong mô hình hồi quy kiểm duyệt Gaussian Tobit MLE cấp nghiên cứu độc lập ($N = 16$), hệ số tác động của nền thực phẩm rắn ($\beta_{\text{rắn}}$) bằng bao nhiêu, bền vững thế nào qua kiểm chứng rút từng nghiên cứu (*Leave-One-Study-Out — LOSO*), và khác biệt ra sao so với hồi quy OLS thông thường khi cắt bỏ các điểm bị chặn LOD ($N = 14$)?
- **RQ3 (Động lực vận hành, hóa lý RONS và cấu trúc mô nội bài — Tầng 2):** Trong các thực nghiệm thiết kế yếu tố đầy đủ, thời gian rửa tại chỗ (`P05`), tương tác số đầu phun $\times$ thể tích nước cùng nồng độ $\text{H}_2\text{O}_2$ (`P10`), và đặc tính cấu trúc mô / vách tế bào vi khuẩn Gram âm vs Gram dương (`P02`) chi phối hiệu lực PAW theo quy luật định lượng nào?

---

## 4. Hệ thống Giả thuyết Nghiên cứu & Giả thuyết Thống kê (Explicit Null & Alternative Hypotheses)

Mọi kiểm định suy luận trong dự án được ấn định trước ở mức ý nghĩa hai phía **$\alpha = 0,05$** (*two-sided significance level*), đi kèm ước lượng cỡ ảnh hưởng (*effect size*) và khoảng tin cậy $95\%$ ($95\%\text{ CI}$).

### 4.1. Nhóm Giả thuyết 1 ($H_{01} / H_{a1}$): So sánh hiệu lực khử nhiễm giữa hai tầng nền mẫu và chế độ tiếp xúc (Mục tiêu 1)
Gọi Nhóm 1 là Huyền phù lỏng / Rửa tại chỗ ($n_1 = 11$, trong đó $9$ bài không bị chặn LOD) và Nhóm 2 là Thực phẩm rắn xử lý bằng PAW tạo sẵn ($n_2 = 11$, toàn bộ không bị chặn LOD).

- **1A. Trên thang đo liên tục không bị chặn LOD ($N = 20$, kiểm định Welch's $t$-test & Mann–Whitney $U$):**
  - **Giả thuyết không ($H_{01a}$):** Không có sự khác biệt về mức giảm mật độ vi sinh vật trung bình (hoặc phân phối vị trí trung vị) giữa nhóm Huyền phù lỏng/Tại chỗ và nhóm Thực phẩm rắn tạo sẵn:
    $$H_{01a}: \mu_1 - \mu_2 = 0 \quad \text{(và trên thứ hạng phi tham số: } P(Y_1 > Y_2) = 0,5\text{)}$$
  - **Giả thuyết đối ($H_{a1a}$):** Có sự khác biệt có ý nghĩa thống kê về mức giảm mật độ vi sinh vật giữa hai nhóm (kỳ vọng sinh học nhóm Huyền phù/Tại chỗ đạt mức giảm cao hơn):
    $$H_{a1a}: \mu_1 - \mu_2 \neq 0 \quad \text{(và } P(Y_1 > Y_2) \neq 0,5\text{)}$$

- **1B. Trên toàn kho bảo toàn dữ liệu bị chặn phải tại ngưỡng LOD ($N = 22$, kiểm định Log-Rank, Peto–Prentice & Kruskal–Wallis 3 tầng):**
  - Gọi $S_g(y) = P(Y_g^* > y)$ là hàm xác suất vượt ngưỡng khử nhiễm $y\ (\log_{10}\text{ CFU})$ của nhóm $g \in \{1, 2\}$, trong đó $Y_g^*$ là mức giảm vi sinh vật thực sự (có thể bị chặn phải tại cận LOD $C_i$ khi $\delta_i = 0$).
  - **Giả thuyết không ($H_{01b}$):** Hai nhóm có đường cong xác suất vượt ngưỡng khử nhiễm hoàn toàn trùng nhau trên toàn miền $y > 0$ (và khi tách 3 tầng Huyền phù lỏng, Vỏ trứng tại chỗ, Thực phẩm rắn: $F_{1a} = F_{1b} = F_{1c}$):
    $$H_{01b}: S_1(y) = S_2(y) \quad \forall y > 0$$
  - **Giả thuyết đối ($H_{a1b}$):** Đường cong xác suất vượt ngưỡng khử nhiễm của hai nhóm khác biệt có ý nghĩa thống kê:
    $$H_{a1b}: \exists\, y > 0 \text{ sao cho } S_1(y) \neq S_2(y)$$

- **1C. Trên kết cục nhị phân đạt chuẩn khử nhiễm thực tiễn $\ge 3,0\ \log_{10}\text{ CFU}$ ($N = 22$, kiểm định chính xác Fisher & Pearson $\chi^2$):**
  - Gọi $p_1, p_2$ lần lượt là xác suất một nghiên cứu độc lập đạt mức giảm $\ge 3,0\ \log_{10}$ ($\ge 99,9\%$) ở Nhóm 1 và Nhóm 2.
  - **Giả thuyết không ($H_{01c}$):** Tỷ lệ đạt ngưỡng khử nhiễm $\ge 3,0\ \log_{10}$ độc lập với tầng nền mẫu/chế độ xử lý:
    $$H_{01c}: p_1 = p_2 \quad \Longleftrightarrow \quad \text{OR} = \frac{p_1/(1-p_1)}{p_2/(1-p_2)} = 1$$
  - **Giả thuyết đối ($H_{a1c}$):** Tỷ lệ đạt ngưỡng khử nhiễm $\ge 3,0\ \log_{10}$ khác biệt có ý nghĩa thống kê giữa hai nhóm:
    $$H_{a1c}: p_1 \neq p_2 \quad \Longleftrightarrow \quad \text{OR} \neq 1$$

### 4.2. Nhóm Giả thuyết 2 ($H_{02} / H_{a2}$): Tác động độc lập của nền thực phẩm rắn trong mô hình hồi quy kiểm duyệt đa biến (Mục tiêu 2)
Trên $N = 16$ nghiên cứu độc lập báo cáo đầy đủ đồng thời $\text{pH}$ và thời gian tiếp xúc $t_i$ (phút), xét mô hình hồi quy Gaussian Tobit MLE bị chặn phải cho hiệu lực khử khuẩn tiềm ẩn thực sự $Y_i^*$:
$$Y_i^* = \beta_0 + \beta_{\text{rắn}}\,\mathbb{I}(\text{Solid}_i = 1) + \beta_{\text{pH}}\,\text{pH}_i + \beta_{t}\,t_i + \varepsilon_i, \qquad \varepsilon_i \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \sigma^2)$$
với cơ chế quan sát kiểm duyệt phải:
$$Y_i = \begin{cases} Y_i^* & \text{nếu } \delta_i = 1 \text{ (quan sát giá trị điểm không bị chặn LOD)} \\ C_i & \text{nếu } \delta_i = 0 \text{ và } Y_i^* \ge C_i \text{ (chạm trần phát hiện LOD tại } C_i\text{)} \end{cases}$$

- **Giả thuyết không ($H_{02}$):** Sau khi giữ cố định độ axit ($\text{pH}$) và thời gian tiếp xúc ($t$), nền thực phẩm rắn xử lý bằng PAW tạo sẵn không có tác động độc lập lên hiệu lực bất hoạt vi sinh vật tiềm ẩn (cũng như giả thuyết gộp toàn mô hình $H_{02,\text{global}}: \beta_{\text{rắn}} = \beta_{\text{pH}} = \beta_t = 0$ qua kiểm định tỷ số hợp lý Likelihood Ratio $\text{LR }\chi^2(3)$):
  $$H_{02}: \beta_{\text{rắn}} = 0 \quad \big|\ (\text{pH},\, t)$$
- **Giả thuyết đối ($H_{a2}$):** Ngay cả khi giữ cố định cùng mức $\text{pH}$ và cùng thời gian tiếp xúc, nền thực phẩm rắn xử lý bằng PAW tạo sẵn vẫn làm thay đổi có ý nghĩa thống kê (kỳ vọng chiều sinh hóa $\beta_{\text{rắn}} < 0$, tức làm suy giảm độc lập) hiệu lực bất hoạt vi sinh vật:
  $$H_{a2}: \beta_{\text{rắn}} \neq 0 \quad \big|\ (\text{pH},\, t)$$

### 4.3. Nhóm Giả thuyết 3 ($H_{03} / H_{a3}$): Cơ chế vận hành thiết bị, hóa lý RONS và cấu trúc mô nội bài (Mục tiêu 3)
- **3A. Động học thời gian rửa tại chỗ trên vỏ trứng (`P05`, 4 mốc $30, 60, 90, 120\text{ s}$ — One-Way ANOVA):**
  - $H_{03a}: \mu_{30\text{s}} = \mu_{60\text{s}} = \mu_{90\text{s}} = \mu_{120\text{s}}$ (thời gian phóng điện rửa tại chỗ không làm thay đổi mức giảm *S.* Enteritidis).
  - $H_{a3a}: \exists\, j \neq k \text{ sao cho } \mu_j \neq \mu_k$ (kéo dài thời gian phóng điện tại chỗ làm thay đổi có ý nghĩa mức giảm khuẩn).
- **3B. Tương tác số đầu phun $\times$ thể tích nước và động lực $\text{H}_2\text{O}_2$ tại chỗ (`P10`, 24 ô giai thừa có chặn khối & 15 ô 2-jet đủ RONS):**
  - $H_{03b}: (\alpha\gamma)_{jk} = 0\ \forall j,k$ và $\beta_{\text{H}_2\text{O}_2} = 0$ (hiệu ứng pha loãng thể tích nước không phụ thuộc số đầu phun plasma; nồng độ $\text{H}_2\text{O}_2$ không liên hệ tuyến tính độc lập với hiệu lực khử khuẩn khi giữ cố định $\text{ORP}$ và thời gian).
  - $H_{a3b}: \exists\, j,k: (\alpha\gamma)_{jk} \neq 0$ và $\beta_{\text{H}_2\text{O}_2} \neq 0$ (tồn tại tương tác số đầu phun $\times$ thể tích nước — trong đó 2 đầu phun khắc phục sự suy giảm hiệu lực do pha loãng thể tích ở 1 đầu phun — và $\text{H}_2\text{O}_2$ cùng thời gian tiếp xúc là động lực hóa lý trực tiếp).
- **3C. Khác biệt theo cấu trúc vách tế bào vi khuẩn và địa hình mô thịt gà (`P02`, 18 cặp khối trực giao $L_9$, 36 ô sạch):**
  - $H_{03c}: \mu_{\text{diff, loài}} = \mu_{\text{E. coli}} - \mu_{\text{S. aureus}} = 0$ và $\mu_{\text{diff, mô}} = \mu_{\text{da thô}} - \mu_{\text{cơ}} = 0$ (trong cùng điều kiện nhiệt độ, thời gian và độ dày mẫu, độ nhạy với PAW không khác nhau giữa *E. coli* và *S. aureus*, cũng như giữa bề mặt da gà thô và mô cơ gà).
  - $H_{a3c}: \mu_{\text{diff, loài}} \neq 0$ và $\mu_{\text{diff, mô}} \neq 0$ (sự khác biệt cấu trúc vách tế bào Gram âm/Gram dương và thành phần hóa sinh bề mặt da/cơ tạo ra mức đáp ứng khử nhiễm khác biệt có ý nghĩa thống kê).

---

## 5. Tác động Kỳ vọng của Nghiên cứu (Expected Biomedical, Engineering & Methodological Impact)

1. **Định hướng thiết kế thiết bị khử nhiễm thực phẩm và y sinh thế hệ mới (Device & Process Engineering Impact):**
   - Chứng minh bằng con số định lượng rằng không thể ngoại suy trực tiếp hiệu lực $4\text{–}6\ \log_{10}$ của PAW trong ống nghiệm sang dây chuyền rửa thịt, thủy sản hay nông sản tự nhiên bằng bình PAW tạo sẵn (*off-site*) vì mức phạt nền mẫu lên tới xấp xỉ $-2,0\ \log_{10}\text{ CFU}$ ngay ở cùng $\text{pH}$ và thời gian tiếp xúc.
   - Cung cấp cơ sở thực chứng để các kỹ sư chuyển dịch kiến trúc thiết bị sang **buồng rửa phóng điện tại chỗ đa đầu phun (*multi-jet in-situ plasma reactors*)** hoặc tích hợp năng lượng cơ học nhẹ (như sóng siêu âm / cavitation) nhằm bù đắp tốc độ tiêu hao RONS bởi protein bề mặt và phá vỡ lớp che chắn vi mô.
2. **Bảo vệ an toàn vi sinh y tế công cộng và quản trị rủi ro HACCP (Public Health & Clinical Safety Impact):**
   - Ngăn chặn rủi ro **Dương tính giả về hiệu lực khử trùng (*False-Positive Efficacy Risk*)**: giúp nhà quản lý ATTP và các cơ sở sơ chế thực phẩm tránh ban hành quy trình rửa PAW tạo sẵn đơn thuần cho thịt gia cầm/thủy sản tươi sống khi hiệu lực thực tế dưới $2,5\ \log_{10}$, qua đó phòng ngừa nguy cơ tồn dư *Salmonella*, *E. coli* và *S. aureus* gây ngộ độc thực phẩm tập thể.
   - Ngược lại, chỉ rõ cửa sổ ứng dụng khả thi của PAW axit mạnh ($\text{pH} \le 2,8$, tiếp xúc $10\text{–}15\text{ phút}$) trên nông sản bề mặt trơn ít tiết đạm hoặc rửa vỏ trứng tại chỗ ($\ge 3,6\ \log_{10}$), giúp giảm sự phụ thuộc không cần thiết vào hóa chất clo sinh phụ phẩm THMs.
3. **Chuẩn hóa phương pháp luận thống kê cho dữ liệu vi sinh bị chặn ngưỡng phát hiện (Biostatistical Methodology Impact):**
   - Thiết lập một quy trình chuẩn mực, hoàn toàn tái lập trên mã nguồn mở Python kết hợp **chống lặp giả cấp nghiên cứu ($1\text{ bài} = 1\text{ đại diện chuẩn}$ + 5 kịch bản độ nhạy)** với **phân tích sống còn vượt ngưỡng (Kaplan–Meier, Log-Rank, Peto–Prentice)** và **hồi quy kiểm duyệt Gaussian Tobit MLE + kiểm chứng chéo LOSO**.
   - Lượng hóa trực tiếp độ chệch cắt cụt (*truncation bias*: OLS bỏ 2 bài LOD làm co hẹp ước lượng từ $-1,998$ xuống $-1,720\ \log_{10}$ và đánh mất ý nghĩa kiểm định $F$ toàn mô hình), làm tài liệu nghiên cứu tình huống (*Case Study*) mẫu mực cho sinh viên Khoa học Dữ liệu Y sinh khi xử lý các phép đo sinh học/lâm sàng bị giới hạn bởi ngưỡng phát hiện thiết bị (LOD/LOQ).
