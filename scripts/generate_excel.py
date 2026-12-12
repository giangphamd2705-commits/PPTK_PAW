# -*- coding: utf-8 -*-
"""
Script to generate the reference analysis Excel table for folder tai_lieu_tham_khao_paw
- Excludes Taguchi (out of scope).
- Exactly 1-2 concise sentences for Tóm tắt, Phương pháp, Kết quả, Tiền xử lý.
- Bullet points in Dataset preserved with report page/table locations.
- Direct clickable hyperlink inserted in 'Link dataset' with display text exactly "Dataset".
"""

import os
import xlsxwriter

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out_paths = [
    os.path.join(REPO_ROOT, "reports", "supplementary", "Phan_tich_tai_lieu_tham_khao_PAW.xlsx")
]

data = [
    {
        "no": 1,
        "title": "Impact of plasma-activated water on germination, growth, and production of green leafy vegetables",
        "year": 2024,
        "link_paper": "https://doi.org/10.1063/5.0205372",
        "dataset": (
            "• Tập mẫu hạt giống rau ăn lá (từ NARC Nepal):\n"
            "  - Cải bẹ xanh (Brassica juncea): giống Rayo Manakamana và Rayo Marpha.\n"
            "  - Rau chân vịt (Spinacia oleracea): giống Palungo.\n"
            "  - Cải xoong đất (Lepidium sativum): giống Chamsur.\n"
            "• Tập dữ liệu điều chế & thí nghiệm PAW:\n"
            "  - 40 mL nước khử ion hoạt hóa bằng hồ quang trượt ở 5 mốc: 0, 5, 10, 15, 20 phút.\n"
            "  - Gieo cốc phân trùn quế (80g), 10 hạt/cốc, lặp 3 lần (n = 30 hạt/nghiệm thức), theo dõi 21 ngày.\n"
            "• Vị trí số liệu trong báo cáo: Trang 3-7 (Bảng & Hình 2 đến 9).\n"
            "• Nguồn hạt giống NARC: https://narc.gov.np"
        ),
        "link_dataset": "https://doi.org/10.1063/5.0205372",
        "summary": "Đánh giá ảnh hưởng của nước hoạt hóa plasma (PAW) từ hồ quang trượt đến khả năng nảy mầm, sinh trưởng và năng suất của 4 loại rau ăn lá tại Nepal. Nghiên cứu hướng tới việc ứng dụng PAW làm giải pháp xanh thay thế phân bón hóa học.",
        "method": "Điều chế PAW bằng phóng điện hồ quang trượt (3.6 kV DC, khí nén 20 LPM) trong 5–20 phút để tưới hạt giống gieo trên giá thể phân trùn quế. Theo dõi tỷ lệ nảy mầm sau 72 giờ và các chỉ tiêu sinh trưởng thân rễ, diệp lục sau 21 ngày.",
        "results": "Xử lý PAW trong 10–15 phút cho hiệu quả tối ưu, giúp tăng tốc độ hút nước, tỷ lệ nảy mầm đạt tới 96.67% và cải thiện rõ rệt sinh khối cây con. Kích hoạt quá 20 phút làm giảm hiệu quả do nước bị acid hóa sâu (pH 4.97) và dư thừa RONS.",
        "preprocessing": "Hạt giống được chọn lọc, cân khối lượng ban đầu và ngâm 10 mL nước thử nghiệm để đo độ thẩm thấu. Nước nguồn được khử ion trước khi kích hoạt plasma và đất trồng được chuẩn hóa đồng nhất 80 g/cốc."
    },
    {
        "no": 2,
        "title": "Khảo sát ảnh hưởng của plasma lạnh đến tăng trưởng và hàm lượng của một số hợp chất hữu cơ trong rong nho (Caulerpa lentillifera) ở điều kiện in vitro",
        "year": 2025,
        "link_paper": "Luận văn Thạc sĩ Sinh học, Viện Hàn lâm KH&CN VN - Học viện KH&CN (TP.HCM, 2025)",
        "dataset": (
            "• Mẫu thực vật thí nghiệm:\n"
            "  - Rong nho biển (Caulerpa lentillifera) khỏe mạnh, nhánh đứng 3 - 5 cm, khối lượng ~1.0 g/nhánh thu từ Cam Ranh, Khánh Hòa.\n"
            "• Tập dữ liệu nước biển hoạt hóa plasma (PASW):\n"
            "  - Nước biển tự nhiên 30‰ lọc màng 0.45 µm và tiệt trùng UV.\n"
            "  - Hoạt hóa bằng hệ plasma DBD ở 6 mốc: 5, 10, 15, 20, 25, 30 phút (H5 - H30).\n"
            "• Tập dữ liệu bố trí in vitro:\n"
            "  - 3 nhóm nghiệm thức: Đối chứng, PASW đơn lẻ và PASW kết hợp bổ sung dinh dưỡng Provasoli cải tiến (lặp lại 3 lần).\n"
            "• Vị trí số liệu trong luận văn: Trang 23-44 (Chương 3: Bảng 3.1 - 3.8 và Hình 3.1 - 3.14)."
        ),
        "link_dataset": "https://gust.edu.vn",
        "summary": "Nghiên cứu ứng dụng nước biển hoạt hóa plasma (PASW) nhằm thúc đẩy tăng trưởng sinh khối và hàm lượng các hợp chất sinh học trong rong nho in vitro. Xác định điều kiện xử lý plasma tối ưu và đánh giá khả năng phối hợp cùng môi trường dinh dưỡng.",
        "method": "Sử dụng hệ phóng điện rào cản điện môi (DBD) kích hoạt nước biển tự nhiên theo các mốc từ 5–30 phút. Nhánh rong nho được nuôi cấy in vitro trong các nghiệm thức PASW đơn lẻ hoặc kết hợp dinh dưỡng Provasoli cải tiến để đo tốc độ sinh trưởng và các chỉ tiêu hóa sinh.",
        "results": "Nghiệm thức PASW hoạt hóa 15–20 phút kết hợp dinh dưỡng giúp rong nho đạt tốc độ tăng trưởng cao nhất, hàm lượng protein tăng gấp 2.3 lần và tích lũy mạnh flavonoid, phenolic. Kích hoạt trên 25 phút gây ngộ độc RONS làm kìm hãm quang hợp và giảm sinh khối.",
        "preprocessing": "Rong nho được tuyển chọn nhánh khỏe mạnh (3–5 cm, ~1 g), làm sạch tạp chất và rửa bằng nước biển lọc vô trùng. Nước biển tự nhiên được lọc qua màng 0.45 µm và tiệt trùng bằng tia cực tím (UV) trước khi hoạt hóa plasma."
    },
    {
        "no": 3,
        "title": "Effects of plasma-activated water treatment on seed germination and growth of mung bean sprouts",
        "year": 2020,
        "link_paper": "https://doi.org/10.1080/16583655.2020.1778326",
        "dataset": (
            "• Mẫu hạt giống thí nghiệm:\n"
            "  - Hạt đậu xanh (Vigna radiata - giống Zhonglv 5 từ Viện Khoa học Cây trồng, CAAS).\n"
            "• Tập dữ liệu điều chế PAW:\n"
            "  - 40 mL nước khử ion xử lý bằng tia plasma áp suất khí quyển (APPJ, khí Argon) ở 4 mốc: 15s, 30s, 60s, 90s và đối chứng.\n"
            "• Tập dữ liệu nảy mầm & hóa sinh:\n"
            "  - 100 hạt/đĩa Petri, lặp lại 3 lần (n = 300 hạt/nghiệm thức); ngâm 6h ở 25°C.\n"
            "  - Đo nảy mầm sau 24h, 48h, 72h; đo chiều dài mầm, sinh khối và hàm lượng phenolic, flavonoid sau 5 ngày.\n"
            "• Vị trí số liệu trong bài báo: Trang 824-828 (Bảng 1 - 2, Hình 1 - 6).\n"
            "• Cơ quan lưu trữ nguồn giống CAAS: http://ics.caas.cn/en/"
        ),
        "link_dataset": "https://doi.org/10.1080/16583655.2020.1778326",
        "summary": "Khảo sát tác động của PAW từ tia plasma áp suất khí quyển theo các thời gian xử lý khác nhau đến khả năng nảy mầm và sinh trưởng của giá đậu xanh. Đánh giá sự tích lũy các hoạt chất chống oxy hóa tự nhiên gồm phenolic và flavonoid trong mầm giá.",
        "method": "Kích hoạt nước khử ion bằng tia plasma lạnh APPJ khí Argon trong 15–90 giây, sau đó ngâm hạt giống trong 6 giờ ở 25°C. Ủ hạt trong bóng tối để theo dõi tỷ lệ nảy mầm theo thời gian và định lượng sinh khối, hàm lượng phenolic, flavonoid sau 5 ngày.",
        "results": "Nghiệm thức PAW xử lý 15 giây (PAW15) mang lại hiệu quả tốt nhất, giúp tỷ lệ nảy mầm sau 24 giờ đạt 96.67% (vượt trội so với 82.67% ở đối chứng) và tăng 23.9% chiều dài mầm. Xử lý kéo dài từ 60–90 giây gây ức chế sinh trưởng do nước bị acid hóa mạnh (pH ~3.09) và tích tụ quá mức H2O2.",
        "preprocessing": "Tuyển chọn hạt giống đồng đều, nguyên vẹn và khử trùng bề mặt bằng ethanol 75% trong 1 phút trước khi rửa lại 3 lần bằng nước cất vô trùng. Hạt được ngâm ngập trong PAW hoặc nước cất theo tỷ lệ khối lượng/thể tích 1:5 trong 6 giờ ở 25°C."
    },
    {
        "no": 4,
        "title": "Impact of Plasma-Activated Water (PAW) on Seed Germination of Soybean",
        "year": 2021,
        "link_paper": "https://doi.org/10.1155/2021/7517052",
        "dataset": (
            "• Mẫu hạt giống thực vật:\n"
            "  - Hạt đậu nành (Glycine max L.) thu thập tại Nepal, chọn hạt chắc mẩy, đồng đều.\n"
            "• Tập dữ liệu nước nguồn & điều chế PAW:\n"
            "  - 60 mL nước giếng tự nhiên đo phổ khoáng ICP-OES trước và sau phóng điện DBD 50 Hz ở mốc: 1, 5, 10, 15, 20 phút.\n"
            "• Tập dữ liệu động học nảy mầm & sinh trưởng 30 ngày:\n"
            "  - Tính toán 7 chỉ số nảy mầm: FGP, MGT, MGR, CVt, CVG, GI, G-value.\n"
            "  - Chiều dài rễ, chiều dài thân và hàm lượng chlorophyll a, b, carotenoid đến ngày thứ 30.\n"
            "• Vị trí số liệu trong bài báo: Trang 4-9 (Bảng 1 - 4, Hình 2 - 9)."
        ),
        "link_dataset": "https://doi.org/10.1155/2021/7517052",
        "summary": "Khảo sát tác động kích thích của PAW điều chế từ nước giếng tự nhiên đến khả năng nảy mầm và sinh trưởng lâu dài của hạt đậu nành. Đánh giá tiềm năng sử dụng PAW như nguồn vi phân bón giàu nitơ thân thiện với môi trường.",
        "method": "Sử dụng hệ phản ứng DBD 50 Hz kích hoạt nước giếng trong các mốc 1–20 phút để ngâm và tưới cho hạt đậu nành. Theo dõi 7 chỉ số động học nảy mầm và tiến hành nuôi cây trong 30 ngày để đo chiều dài rễ, thân cùng sắc tố quang hợp.",
        "results": "Tưới PAW nâng tỷ lệ nảy mầm cuối cùng của hạt đậu nành lên 93.33% (đối chứng đạt 83.33%) và gia tăng chiều dài rễ mầm lên 17.5 cm sau 30 ngày. Hàm lượng chlorophyll a trong lá tăng mạnh lên 44.2 mg/g giúp cây con sinh trưởng khỏe mạnh hơn.",
        "preprocessing": "Hạt đậu nành được lựa chọn đồng đều về kích thước và nguyên vẹn vỏ hạt trước khi khử trùng bề mặt. Nước giếng tự nhiên được phân tích thành phần khoáng vi lượng ban đầu bằng ICP-OES trước khi tiến hành phóng điện plasma."
    },
    {
        "no": 5,
        "title": "On the Possibilities of Straightforward Characterization of Plasma Activated Water",
        "year": 2019,
        "link_paper": "https://doi.org/10.1007/s11090-019-09976-7",
        "dataset": (
            "• Hệ mẫu điều chế PAW:\n"
            "  - 200 - 500 mL nước khử ion Milli-Q tổng hợp bằng hệ thiết bị PAW hồ quang nóng 150 W.\n"
            "• Dải thông số năng lượng & chế độ nhiệt:\n"
            "  - Mật độ năng lượng từ 50 kJ/L đến hơn 600 kJ/L.\n"
            "  - 2 chế độ nhiệt: Làm mát chủ động (< 30°C) và không làm mát (> 70°C).\n"
            "• Tập dữ liệu đối chứng đo lường RONS:\n"
            "  - Đối chứng nồng độ NO2-, NO3-, H2O2 giữa quang phổ UV-Vis chuẩn với que thử Quantofix, cảm biến pH/ORP/EC và chuẩn độ acid-bazơ.\n"
            "• Vị trí số liệu trong bài báo: Trang 604-624 (Bảng 1 - 9, Hình 2 - 20)."
        ),
        "link_dataset": "https://doi.org/10.1007/s11090-019-09976-7",
        "summary": "Khảo sát động học hình thành các gốc RONS trong PAW tạo bởi phóng điện hồ quang nóng và đánh giá độ chuẩn xác của các phương pháp đo nhanh tại chỗ. Nghiên cứu hướng đến việc đơn giản hóa kiểm chuẩn chất lượng PAW phục vụ ứng dụng nông nghiệp.",
        "method": "Tổng hợp PAW từ nước khử ion bằng bộ phóng điện hồ quang nóng công suất 150 W với dải mật độ năng lượng từ 50–600 kJ/L ở hai chế độ có và không làm mát. Đối chứng kết quả đo RONS giữa các que thử nhanh, cảm biến điện hóa với phép đo quang phổ chuẩn phòng thí nghiệm.",
        "results": "Hồ quang nóng tạo ra mật độ nitrat và nitrit rất cao (hàng trăm mg/L), trong đó hệ thống làm mát tích cực đóng vai trò then chốt bảo toàn H2O2 và ức chế sự nhiệt phân RONS. Phép đo kết hợp que thử phản ứng màu và cảm biến pH/EC cho độ tin cậy cao, tương quan chặt chẽ với quang phổ UV-Vis.",
        "preprocessing": "Sử dụng nước khử ion Milli-Q để loại bỏ hoàn toàn các tạp chất và ion khoáng nền. Hiệu chuẩn đa điểm định kỳ cho các điện cực đo pH, ORP và thiết lập hệ thống sinh hàn tuần hoàn để kiểm soát nhiệt độ nước ban đầu."
    },
    {
        "no": 6,
        "title": "Treatment of Pea Seeds with Plasma Activated Water to Enhance Germination, Plant Growth, and Plant Composition",
        "year": 2022,
        "link_paper": "https://doi.org/10.1007/s11090-021-10211-5",
        "dataset": (
            "• Mẫu hạt giống:\n"
            "  - Hạt đậu Hà Lan (Pisum sativum L.) thu mua từ Viện Nghiên cứu Nông nghiệp Ấn Độ (ICAR-IARI, New Delhi); độ ẩm 10-12%.\n"
            "• Tập dữ liệu xử lý PAW:\n"
            "  - 50 mL nước khử ion điều chế bằng bút tia plasma PPJ (10 kV, 40 kHz) ở 4 mốc: 5, 10, 15, 20 phút.\n"
            "• Tập dữ liệu bề mặt & sinh học:\n"
            "  - Đo góc tiếp xúc nước (WCA) và ảnh FE-SEM bề mặt vỏ hạt.\n"
            "  - Đo nảy mầm đĩa Petri: 20 hạt/đĩa, lặp 3 lần (n = 60 hạt/nghiệm thức) và trồng chậu 15 ngày.\n"
            "  - Đo chlorophyll a, b, đường hòa tan, protein tổng và enzyme CAT, APX, SOD.\n"
            "• Vị trí số liệu trong bài báo: Trang 264-278 (Bảng 1 - 4, Hình 1 - 10) & File bổ trợ trực tuyến ESM.\n"
            "• Viện ICAR-IARI: https://iari.res.in"
        ),
        "link_dataset": "https://doi.org/10.1007/s11090-021-10211-5",
        "summary": "Làm rõ cơ chế biến tính bề mặt vỏ hạt đậu Hà Lan bằng PAW nhằm thúc đẩy tốc độ hút nước, gia tăng tỷ lệ nảy mầm và cải thiện sinh khối cây con. Đánh giá sự biến đổi trao đổi chất và hoạt tính enzyme chống oxy hóa trong cây.",
        "method": "Điều chế PAW bằng bút tia plasma PPJ (10 kV, 40 kHz) trong 5–20 phút để ngâm hạt đậu Hà Lan trong 4 giờ trước khi gieo. Phân tích hình thái vỏ hạt bằng FE-SEM, đo góc tiếp xúc nước (WCA), tỷ lệ nảy mầm và hàm lượng protein, đường, diệp lục sau 15 ngày trồng.",
        "results": "PAW 15 phút loại bỏ lớp sáp kỵ nước tự nhiên, giảm góc tiếp xúc từ 88.5° xuống 42.1°, giúp tỷ lệ nảy mầm đạt 95% và tăng 48.6% chỉ số sức sống. Chiều dài thân rễ tăng 29–38%, đồng thời tích lũy đường hòa tan, protein và kích hoạt mạnh các enzyme CAT, SOD, APX.",
        "preprocessing": "Hạt đậu Hà Lan được tuyển chọn kích thước đồng nhất và khử trùng bề mặt bằng dung dịch NaOCl 1% trong 3 phút rồi rửa sạch 5 lần với nước khử ion. Hạt sau đó được ngâm ngập trong PAW hoặc nước khử ion 4 giờ ở nhiệt độ phòng trước khi gieo."
    },
    {
        "no": 7,
        "title": "Plasma activated water: the next generation eco-friendly stimulant for enhancing plant seed germination, vigor and increased enzyme activity, a study on black gram (Vigna mungo L.)",
        "year": 2020,
        "link_paper": "https://doi.org/10.1007/s11090-019-10028-3",
        "dataset": (
            "• Mẫu hạt giống:\n"
            "  - Hạt đậu muồng đen (Vigna mungo L. - giống thuần BARI Mash-3 từ Viện BARI, Bangladesh).\n"
            "• Tập dữ liệu điều chế PAW:\n"
            "  - 50 mL nước khử ion xử lý phóng điện bề mặt AC cao áp (7.5 kV, 50 Hz) ở mốc: 0, 1, 3, 6, 9 phút.\n"
            "• Tập dữ liệu sinh lý, hóa sinh & sinh học phân tử:\n"
            "  - Nảy mầm đĩa Petri: 50 hạt/đĩa, lặp 3 lần (n = 150 hạt/nghiệm thức); nuôi cây 14 ngày.\n"
            "  - Đo H2O2 nội sinh, hoạt tính enzyme Catalase (CAT) và Guaiacol peroxidase (GPX).\n"
            "  - Cấu trúc H2O2 từ cơ sở dữ liệu NCBI PubChem (CID: 784: https://pubchem.ncbi.nlm.nih.gov/compound/784).\n"
            "  - Trình tự mồi và mức phiên mã gen VmCAT bằng RT-PCR.\n"
            "• Vị trí số liệu trong bài báo: Trang 123-140 (Bảng 1 - 4, Hình 1 - 13) & File bổ trợ trực tuyến Table S1."
        ),
        "link_dataset": "https://doi.org/10.1007/s11090-019-10028-3",
        "summary": "Đánh giá hiệu quả của PAW như chất kích thích sinh học xanh giúp nâng cao tỷ lệ nảy mầm, hoạt tính enzyme chống oxy hóa và kích hoạt gen phòng vệ ở hạt đậu đen. Làm rõ vai trò truyền tín hiệu sinh học của các hợp chất RONS nội sinh.",
        "method": "Kích hoạt nước khử ion bằng hệ plasma bề mặt AC cao áp (7.5 kV, 50 Hz) trong các mốc 1–9 phút rồi ngâm hạt đậu đen trong 24 giờ. Theo dõi động học nảy mầm, đo hoạt tính enzyme Catalase/GPX và phân tích mức phiên mã gen VmCAT bằng kỹ thuật bán định lượng RT-PCR.",
        "results": "Nghiệm thức PAW xử lý 3 và 6 phút giúp tỷ lệ nảy mầm đạt tuyệt đối 100% sau 48 giờ và tăng 68.4% chỉ số sức sống mầm. Mức tích lũy H2O2 nội sinh hợp lý giúp kích hoạt enzyme Catalase tăng gấp 2.1 lần và cảm ứng tăng cường biểu hiện gen đề kháng VmCAT trong rễ.",
        "preprocessing": "Hạt đậu đen được tuyển chọn hạt mẩy, không sâu mọt và khử trùng bề mặt bằng cồn ethanol 70% trong 2 phút trước khi tráng 3 lần nước cất. Hạt được ngâm ủ ngập trong 15 mL dung dịch PAW trong 24 giờ ở điều kiện phòng thí nghiệm."
    },
    {
        "no": 8,
        "title": "Plant growth promotion effect of plasma activated water on Lactuca sativa L. cultivated in two different volumes of substrate",
        "year": 2020,
        "link_paper": "https://doi.org/10.1038/s41598-020-77355-w",
        "dataset": (
            "• Mẫu hạt giống thực vật:\n"
            "  - Hạt xà lách thương phẩm (Lactuca sativa L. - giống lai F1 Shangore từ Syngenta Ltd: https://www.syngenta.com).\n"
            "• Tập dữ liệu điều chế PAW:\n"
            "  - Lò phản ứng plasma phun sương; 2 mức nồng độ: PAW I (1.5 mg/L NO3-) và PAW II (3.0 mg/L NO3-).\n"
            "• Tập dữ liệu nảy mầm & trồng chậu nhà kính:\n"
            "  - Nảy mầm đĩa Petri: 100 hạt/đĩa, 3 lần lặp (n = 300 hạt/nghiệm thức).\n"
            "  - Trồng nhà kính ở 2 thể tích giá thể than bùn: chậu nhỏ V1 (400 cm3) và chậu lớn V2 (3200 cm3).\n"
            "  - Đo động học tại 50, 57 và 64 DAT: chiều dài rễ mầm, diện tích lá, diệp lục CCI, sinh khối lá tươi/khô, và dư lượng nitrit/nitrat.\n"
            "• Vị trí số liệu trong bài báo: Trang 3-10 (Bảng 1 - 10, Hình 1 - 4)."
        ),
        "link_dataset": "https://doi.org/10.1038/s41598-020-77355-w",
        "summary": "Đánh giá tác động kích thích sinh trưởng dài hạn của hai nồng độ PAW đến cây xà lách trồng trong hai thể tích giá thể than bùn khác nhau. Kiểm chứng mức độ an toàn vệ sinh thực phẩm thông qua dư lượng nitrat tích lũy trong lá.",
        "method": "Sử dụng lò phản ứng plasma phun sương tạo 2 mức nồng độ PAW (PAW I và PAW II) để phun xử lý hạt và tưới cây xà lách trồng trong chậu 400 cm³ hoặc 3200 cm³. Đánh giá các chỉ tiêu nảy mầm, diện tích lá, hàm lượng diệp lục và dư lượng nitrit/nitrat định kỳ đến ngày thứ 64.",
        "results": "PAW II kết hợp chậu giá thể lớn phát huy hiệu quả vượt trội nhất, làm tăng 17.17% diện tích lá, tăng 10.71% chỉ số diệp lục và nâng sinh khối tươi lên 24.99%. Toàn bộ dư lượng nitrat trong lá đều nằm dưới ngưỡng an toàn theo quy chuẩn châu Âu (<4000 mg/kg).",
        "preprocessing": "Hạt xà lách được ngâm nước cất 5 giờ, khử trùng bề mặt bằng cồn 70% trong 2 phút rồi rửa sạch với nước cất vô trùng. Hạt được gieo trong khay ươm và phun sương trực tiếp 5 mL PAW sau 48 giờ trước khi chuyển sang chậu thí nghiệm."
    },
    {
        "no": 9,
        "title": "Non-thermal Plasma Activated Water for Increasing Germination and Plant Growth of Lactuca sativa L",
        "year": 2021,
        "link_paper": "https://doi.org/10.1007/s11090-021-10210-6",
        "dataset": (
            "• Mẫu hạt giống:\n"
            "  - Hạt giống xà lách (Lactuca sativa L.) thương phẩm, tỷ lệ nảy mầm ban đầu > 90%.\n"
            "• Tập dữ liệu điều chế PAW:\n"
            "  - 100 mL nước cất xử lý bằng hệ DBD khí ba thành phần Ar + N2 + O2 (15 kV, 10 kHz); 6 mốc: 5, 10, 15, 20, 25, 30 phút và đối chứng.\n"
            "• Tập dữ liệu nảy mầm & sinh trưởng:\n"
            "  - Nảy mầm đĩa Petri: 50 hạt/đĩa, lặp 3 lần; đo thế nảy mầm ngày 1, 2, 3 và tỷ lệ nảy mầm đến ngày 7.\n"
            "  - Sinh trưởng cây con 21 ngày: đo chiều dài thân, rễ, diện tích phiến lá, sinh khối tươi/khô và diệp lục tổng số.\n"
            "• Vị trí số liệu trong bài báo: Trang 76-86 (Bảng 1 - 3, Hình 1 - 12)."
        ),
        "link_dataset": "https://doi.org/10.1007/s11090-021-10210-6",
        "summary": "Nghiên cứu ứng dụng PAW điều chế bằng khí hỗn hợp Ar-N2-O2 nhằm nâng cao thế nảy mầm, tỷ lệ nảy mầm và kích thích tăng trưởng cây con xà lách. Xác định ngưỡng thời gian phóng điện tối ưu để tránh tác động tiêu cực của hiện tượng acid hóa.",
        "method": "Kích hoạt nước cất bằng lò phản ứng DBD áp suất khí quyển với dòng khí Ar/N2/O2 (15 kV, 10 kHz) ở các mốc từ 5–30 phút. Hạt xà lách được ngâm và tưới bằng PAW để theo dõi thế nảy mầm trong 3 ngày đầu, tỷ lệ nảy mầm sau 7 ngày và sinh khối sau 21 ngày.",
        "results": "Mốc xử lý 15 phút mang lại hiệu quả cao nhất, gia tăng thế nảy mầm lên tới 117% trong 24 giờ đầu và tăng 35% chiều dài rễ cây con sau 21 ngày. Ngược lại, kích hoạt kéo dài trên 25 phút gây ức chế sinh trưởng rõ rệt do nước bị acid hóa mạnh (pH < 3.2).",
        "preprocessing": "Hạt giống được sàng lọc độ đồng đều và khử trùng bề mặt bằng dung dịch cồn 70% trong 1 phút, sau đó tráng lại bằng nước khử ion. Nước cất được ổn định về nhiệt độ phòng trước và sau quá trình kích hoạt plasma nhằm tránh phân hủy nhiệt các gốc RONS."
    },
    {
        "no": 10,
        "title": "Plasma-Activated Water: Physicochemical Properties, Generation Techniques, and Applications",
        "year": 2023,
        "link_paper": "https://doi.org/10.3390/pr11072213",
        "dataset": (
            "• Loại hình dữ liệu:\n"
            "  - Dữ liệu tổng quan hệ thống khảo sát hơn 170 công trình nghiên cứu quốc tế giai đoạn 2010 - 2023.\n"
            "• Các tập dữ liệu thành phần được chuẩn hóa:\n"
            "  - So sánh đặc tính và hiệu suất năng lượng của 5 nguồn plasma chính (APPJ, DBD, Gliding Arc, Spark, Corona).\n"
            "  - Dữ liệu hóa lý PAW: RONS ngắn hạn và dài hạn, dải pH (2.0 - 7.5), ORP (200 - 650 mV), EC (10 - 1500 µS/cm).\n"
            "  - Dữ liệu ứng dụng trên >15 loài cây trồng (lúa mì, đậu nành, xà lách, ngô, cà chua...).\n"
            "• Vị trí số liệu trong bài báo: Trang 4-15 (Bảng 1 - 6, dữ liệu từ >170 nghiên cứu)."
        ),
        "link_dataset": "https://doi.org/10.3390/pr11072213",
        "summary": "Tổng quan hệ thống về đặc tính hóa lý, các cơ chế phóng điện plasma tạo PAW và tiềm năng ứng dụng toàn diện trong nông nghiệp xanh và chế biến thực phẩm. Tổng hợp các bằng chứng thực nghiệm về hiệu quả kích thích nảy mầm và cung cấp dinh dưỡng nitơ sinh học.",
        "method": "Áp dụng phương pháp phân tích tổng quan hệ thống trên hơn 170 công trình nghiên cứu quốc tế giai đoạn 2010–2023 từ PubMed, Scopus và ScienceDirect. Tổng hợp, đối chiếu định lượng về cơ chế tạo gốc RONS, hiệu suất năng lượng và đáp ứng sinh học của hơn 15 loài cây trồng.",
        "results": "Khẳng định PAW đóng vai trò như nguồn phân bón nitơ sinh học giúp hạt nảy mầm nhanh hơn 15–50% và tăng sinh khối cây trồng từ 10–40% mà không tồn dư chất độc hại. Nhấn mạnh yêu cầu kiểm soát chính xác liều lượng và thời gian xử lý để ngăn ngừa nguy cơ ngộ độc stress oxy hóa.",
        "preprocessing": "Thiết lập khung tiêu chí chọn lọc và loại trừ bài báo khoa học dựa trên tính lặp lại thực nghiệm và độ tin cậy của phương pháp đo RONS. Chuẩn hóa đơn vị đo lường nồng độ và các chỉ số nông sinh học nhằm đảm bảo tính tương quan so sánh giữa các công trình."
    },
    {
        "no": 11,
        "title": "Plasma activated water (PAW): generation, origin of reactive species and biological applications",
        "year": 2020,
        "link_paper": "https://doi.org/10.1088/1361-6463/ab81cf",
        "dataset": (
            "• Loại hình dữ liệu:\n"
            "  - Dữ liệu tổng quan chuyên sâu (Critical Review) từ hơn 200 bài báo nghiên cứu thực nghiệm và mô phỏng số.\n"
            "• Các tập dữ liệu thành phần:\n"
            "  - Động học phản ứng pha khí - lỏng, hằng số tốc độ hình thành peroxynitrite (ONOOH).\n"
            "  - Bảng thông số mật độ dòng, công suất và sản lượng RONS của các kiểu phóng điện (DBD, jet, gliding arc, corona...).\n"
            "  - Bảng đối chứng hiệu quả diệt khuẩn (Gram âm/dương, nấm, biofilm) và dữ liệu tăng trưởng hạt giống.\n"
            "• Vị trí số liệu trong bài báo: Trang 4-22 (Bảng 1 - 5, Hình 1 - 11, tổng hợp từ >200 nghiên cứu)."
        ),
        "link_dataset": "https://doi.org/10.1088/1361-6463/ab81cf",
        "summary": "Tổng thuật chuyên sâu về động học hóa lý của các gốc RONS tại mặt phân cách plasma-lỏng và cơ chế tương tác ở cấp độ phân tử của PAW trong nông nghiệp và y sinh. Phân tích tiềm năng công nghệ và định hướng ứng dụng quy mô công nghiệp trong tương lai.",
        "method": "Phân tích tổng hợp đa ngành trên hơn 200 bài báo thực nghiệm và mô phỏng số học, kết hợp giữa vật lý plasma và sinh học phân tử. Đối chiếu chuỗi phản ứng hình thành RONS pha khí-lỏng, mô hình truyền khối và hiệu lực kháng khuẩn, kích thích nảy mầm trên 20 loài thực vật.",
        "results": "Làm rõ gốc peroxynitrite (ONOOH) sinh ra trong môi trường acid nhẹ là tác nhân oxy hóa chủ đạo giúp khử trùng vi sinh vật mạnh mẽ mà không gây nhờn thuốc. Trong nông nghiệp, RONS nồng độ thấp đóng vai trò phân tử tín hiệu kích hoạt enzyme chống oxy hóa, giúp tăng 10–60% tỷ lệ nảy mầm.",
        "preprocessing": "Phân loại và lập chỉ mục dữ liệu nghiên cứu theo nguồn phóng điện plasma, đối tượng xử lý sinh học và nhiệt độ bảo quản. Chuẩn hóa các hằng số tốc độ phản ứng pha lỏng theo các mô hình nhiệt động học và động học hóa học đã được thực nghiệm kiểm chứng."
    }
]

headers = ['No', 'Tên paper', 'Năm ', 'Link paper', 'Dataset ', 'Link dataset', 'Tóm tắt', 'Phương pháp', 'Kết quả', 'Tiền xử lý']
keys = ['no', 'title', 'year', 'link_paper', 'dataset', 'link_dataset', 'summary', 'method', 'results', 'preprocessing']

col_widths = {
    0: 6.5,   # No
    1: 42.0,  # Tên paper
    2: 8.5,   # Năm
    3: 35.0,  # Link paper
    4: 48.0,  # Dataset
    5: 16.0,  # Link dataset (clean centered "Dataset" hyperlink)
    6: 40.0,  # Tóm tắt (concise)
    7: 40.0,  # Phương pháp (concise)
    8: 42.0,  # Kết quả (concise)
    9: 38.0   # Tiền xử lý (concise)
}

for out_path in out_paths:
    wb = xlsxwriter.Workbook(out_path)
    ws = wb.add_worksheet('Sheet1')
    
    # Freeze top row
    ws.freeze_panes(1, 0)
    
    # Header format
    header_fmt = wb.add_format({
        'font_name': 'Times New Roman',
        'font_size': 12,
        'bold': True,
        'align': 'center',
        'valign': 'vcenter',
        'bg_color': '#D9E1F2',  # Soft professional accent blue
        'border': 1,
        'text_wrap': True
    })
    
    # Regular data format
    cell_fmt = wb.add_format({
        'font_name': 'Times New Roman',
        'font_size': 11,
        'align': 'left',
        'valign': 'top',
        'border': 1,
        'text_wrap': True
    })
    
    # Center-aligned data format (for numbers)
    center_fmt = wb.add_format({
        'font_name': 'Times New Roman',
        'font_size': 11,
        'align': 'center',
        'valign': 'top',
        'border': 1,
        'text_wrap': True
    })
    
    # Link format for Link paper (left-aligned)
    link_left_fmt = wb.add_format({
        'font_name': 'Times New Roman',
        'font_size': 11,
        'font_color': '#0563C1',
        'underline': True,
        'align': 'left',
        'valign': 'top',
        'border': 1,
        'text_wrap': True
    })

    # Link format for Link dataset (center-aligned with text "Dataset")
    link_center_fmt = wb.add_format({
        'font_name': 'Times New Roman',
        'font_size': 11,
        'font_color': '#0563C1',
        'underline': True,
        'align': 'center',
        'valign': 'top',
        'border': 1,
        'text_wrap': True
    })
    
    # Set row height for header
    ws.set_row(0, 32)
    
    # Write headers and set column widths
    for c_idx, h in enumerate(headers):
        ws.write(0, c_idx, h, header_fmt)
        ws.set_column(c_idx, c_idx, col_widths.get(c_idx, 20))
        
    # Write data rows
    for r_idx, row in enumerate(data, start=1):
        ws.set_row(r_idx, 120)  # Clean, well-spaced height for concise text + bulleted dataset
        for c_idx, k in enumerate(keys):
            val = row[k]
            if k == 'no':
                ws.write_number(r_idx, c_idx, val, center_fmt)
            elif k == 'year':
                ws.write_number(r_idx, c_idx, val, center_fmt)
            elif k == 'link_paper':
                if str(val).startswith('http'):
                    ws.write_url(r_idx, c_idx, val, link_left_fmt, string=val)
                else:
                    ws.write(r_idx, c_idx, val, cell_fmt)
            elif k == 'link_dataset':
                # Insert hyperlink directly pointing to the dataset, with display text "Dataset"
                ws.write_url(r_idx, c_idx, val, link_center_fmt, string="Dataset")
            else:
                ws.write(r_idx, c_idx, val, cell_fmt)
                
    wb.close()
    print('Successfully generated:', out_path)
