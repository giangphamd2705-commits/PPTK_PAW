# -*- coding: utf-8 -*-
"""
Generate a concise, course-aligned IEEE Conference A4 Word (.docx) report outline
for the PAW Biomedical Statistics project (HUST).
"""

from pathlib import Path
import docx
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Mm, Pt, RGBColor


def set_section_columns(section, num_cols: int, space_twips: int = 240):
    sectPr = section._sectPr
    for existing in sectPr.xpath("./w:cols"):
        sectPr.remove(existing)
    cols = OxmlElement("w:cols")
    cols.set(qn("w:num"), str(num_cols))
    if num_cols > 1:
        cols.set(qn("w:space"), str(space_twips))
        cols.set(qn("w:equalWidth"), "1")
    sectPr.append(cols)


def set_east_asia_font(style_or_run, font_name: str = "Times New Roman"):
    rPr = style_or_run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), font_name)
    rFonts.set(qn("w:hAnsi"), font_name)
    rFonts.set(qn("w:cs"), font_name)
    rFonts.set(qn("w:eastAsia"), font_name)


def set_small_caps(style_or_run, val: bool = True):
    rPr = style_or_run._element.get_or_add_rPr()
    for el in rPr.findall(qn("w:smallCaps")):
        rPr.remove(el)
    if val:
        sc = OxmlElement("w:smallCaps")
        rPr.append(sc)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for edge, spec in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        for old in tcBorders.findall(qn(f"w:{edge}")):
            tcBorders.remove(old)
        el = OxmlElement(f"w:{edge}")
        if spec is None:
            el.set(qn("w:val"), "none")
        else:
            val, sz, color = spec
            el.set(qn("w:val"), val)
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), color)
        tcBorders.append(el)


def enforce_table_widths(tbl, col_widths):
    """Explicitly sets tblW, tblLayout=fixed, tblGrid, and tcW so Word/WPS/Docs never overflow columns."""
    tblPr = tbl._tbl.tblPr
    for old in tblPr.findall(qn("w:tblW")):
        tblPr.remove(old)
    total_twips = sum(int(round(w.twips)) for w in col_widths)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_twips))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    for old in tblPr.findall(qn("w:tblLayout")):
        tblPr.remove(old)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)

    old_grid = tbl._tbl.find(qn("w:tblGrid"))
    if old_grid is not None:
        tbl._tbl.remove(old_grid)
    new_grid = OxmlElement("w:tblGrid")
    for w in col_widths:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(int(round(w.twips))))
        new_grid.append(gc)
    tblPr.addnext(new_grid)

    for row in tbl.rows:
        for idx, w in enumerate(col_widths):
            cell = row.cells[idx]
            tcPr = cell._tc.get_or_add_tcPr()
            for old in tcPr.findall(qn("w:tcW")):
                tcPr.remove(old)
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(int(round(w.twips))))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)


def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_guide_note(doc: Document, title: str, text: str):
    """Adds a compact teacher-guidance box inside the column (easy to delete after writing)."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.08
    p.paragraph_format.left_indent = Cm(0.18)
    p.paragraph_format.right_indent = Cm(0.1)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    pPr = p._p.get_or_add_pPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="F2F5F9"/>')
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="12" w:space="6" w:color="2B579A"/>'
        f"</w:pBdr>"
    )
    pPr.append(shd)
    pPr.append(pBdr)

    r1 = p.add_run(f"[Gợi ý viết — {title}]: ")
    r1.bold = True
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(8.5)
    r1.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
    set_east_asia_font(r1)

    r2 = p.add_run(text)
    r2.italic = True
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    set_east_asia_font(r2)
    return p


def add_bullet_outline(doc: Document, lead: str, body: str):
    """Adds an IEEE-styled outline point (10pt Times New Roman, clean hanging indent)."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.42)
    p.paragraph_format.first_line_indent = Cm(-0.28)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.05
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    rb = p.add_run("• ")
    rb.font.name = "Times New Roman"
    rb.font.size = Pt(10)
    set_east_asia_font(rb)

    rl = p.add_run(lead)
    rl.bold = True
    rl.font.name = "Times New Roman"
    rl.font.size = Pt(10)
    set_east_asia_font(rl)

    rt = p.add_run(body)
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(10)
    set_east_asia_font(rt)
    return p


def add_body_para(doc: Document, text: str, first_indent_cm: float = 0.38):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(first_indent_cm)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.05
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    set_east_asia_font(r)
    return p


def add_heading_1(doc: Document, roman: str, title: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

    r = p.add_run(f"{roman}. {title}")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    set_east_asia_font(r)
    set_small_caps(r, True)
    return p


def add_heading_5_component(doc: Document, title: str):
    """Unnumbered component head in IEEE (ACKNOWLEDGMENT, REFERENCES)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True

    r = p.add_run(title)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    set_east_asia_font(r)
    set_small_caps(r, True)
    return p


def add_heading_2(doc: Document, letter: str, title: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.keep_with_next = True

    r = p.add_run(f"{letter}. {title}")
    r.italic = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    set_east_asia_font(r)
    return p


def add_ieee_equation(doc: Document, eq_runs: list, eq_num: str):
    """Borderless 2-cell layout within a column: centered equation + right-aligned (n)."""
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    col_widths = [Cm(7.6), Cm(1.0)]
    enforce_table_widths(tbl, col_widths)
    row = tbl.rows[0]
    for idx, w in enumerate(col_widths):
        cell = row.cells[idx]
        cell.width = w
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_borders(cell, None, None, None, None)
        set_cell_margins(cell, top=40, bottom=40, left=20, right=20)

    p_eq = row.cells[0].paragraphs[0]
    p_eq.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_eq.paragraph_format.space_before = Pt(2)
    p_eq.paragraph_format.space_after = Pt(2)
    for txt, is_italic, is_sub in eq_runs:
        r = p_eq.add_run(txt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
        r.italic = is_italic
        if is_sub:
            r.font.subscript = True
        set_east_asia_font(r)

    p_num = row.cells[1].paragraphs[0]
    p_num.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_num.paragraph_format.space_before = Pt(2)
    p_num.paragraph_format.space_after = Pt(2)
    rn = p_num.add_run(f"({eq_num})")
    rn.font.name = "Times New Roman"
    rn.font.size = Pt(10)
    set_east_asia_font(rn)


def add_ieee_table(doc: Document, roman_num: str, caption_text: str, headers: list, rows_data: list, col_widths: list, footnote: str = ""):
    # Table title ABOVE table (8pt centered small caps per IEEE)
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(6)
    p_cap.paragraph_format.space_after = Pt(2)
    p_cap.paragraph_format.keep_with_next = True

    r_num = p_cap.add_run(f"TABLE {roman_num}. ")
    r_num.font.name = "Times New Roman"
    r_num.font.size = Pt(8)
    set_east_asia_font(r_num)

    r_txt = p_cap.add_run(caption_text)
    r_txt.font.name = "Times New Roman"
    r_txt.font.size = Pt(8)
    set_east_asia_font(r_txt)
    set_small_caps(r_txt, True)

    tbl = doc.add_table(rows=1 + len(rows_data), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    enforce_table_widths(tbl, col_widths)

    hdr_cells = tbl.rows[0].cells
    for j, h_text in enumerate(headers):
        cell = hdr_cells[j]
        cell.width = col_widths[j]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_borders(
            cell,
            top=("double", 6, "000000"),
            bottom=("single", 6, "000000"),
            left=None,
            right=None,
        )
        set_cell_margins(cell, top=45, bottom=45, left=50, right=50)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(8)
        set_east_asia_font(r)

    for i, r_data in enumerate(rows_data):
        is_last = i == len(rows_data) - 1
        row_cells = tbl.rows[i + 1].cells
        for j, val in enumerate(r_data):
            cell = row_cells[j]
            cell.width = col_widths[j]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_borders(
                cell,
                top=None,
                bottom=("single", 8, "000000") if is_last else None,
                left=None,
                right=None,
            )
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(8)
            set_east_asia_font(r)

    if footnote:
        p_fn = doc.add_paragraph()
        p_fn.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_fn.paragraph_format.space_before = Pt(2)
        p_fn.paragraph_format.space_after = Pt(5)
        rf = p_fn.add_run(footnote)
        rf.italic = True
        rf.font.name = "Times New Roman"
        rf.font.size = Pt(7.5)
        set_east_asia_font(rf)


def add_ieee_figure(doc: Document, fig_num: int, img_path: Path, width_cm: float, caption_text: str):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(5)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    run_img = p_img.add_run()
    run_img.add_picture(str(img_path), width=Cm(width_cm))

    # IEEE Figure caption BELOW figure (8pt)
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(6)
    p_cap.paragraph_format.line_spacing = 1.04
    rc = p_cap.add_run(f"Fig. {fig_num}. {caption_text}")
    rc.font.name = "Times New Roman"
    rc.font.size = Pt(8)
    set_east_asia_font(rc)


def add_ieee_reference(doc: Document, idx: int, ref_text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(0.55)
    p.paragraph_format.first_line_indent = Cm(-0.55)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.02

    r = p.add_run(f"[{idx}]\t{ref_text}")
    r.font.name = "Times New Roman"
    r.font.size = Pt(8)
    set_east_asia_font(r)
    return p


def build_ieee_outline(output_path: Path):
    doc = Document()

    # Configure base Normal style
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(10)
    set_east_asia_font(normal)

    # Configure Section 0 (1-column header block on A4 per IEEE template)
    sec0 = doc.sections[0]
    sec0.page_width = Mm(210)
    sec0.page_height = Mm(297)
    sec0.top_margin = Mm(19)
    sec0.bottom_margin = Mm(25)
    sec0.left_margin = Mm(14.3)
    sec0.right_margin = Mm(14.3)

    # ==================== 1-COLUMN HEADER: TITLE & AUTHORS ====================
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(12)
    p_title.paragraph_format.line_spacing = 1.12
    rt = p_title.add_run(
        "Hiệu quả khử khuẩn của nước hoạt hóa plasma trên thực phẩm rắn và môi trường lỏng: "
        "Phân tích thống kê thứ cấp 22 nghiên cứu thực nghiệm"
    )
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(21)
    set_east_asia_font(rt)

    # 3-column Author Grid matching IEEE Conference Template
    authors = [
        (
            "Phạm Trường Giang",
            "Khoa/Viện chuyên ngành",
            "Đại học Bách khoa Hà Nội",
            "Hà Nội, Việt Nam",
            "giang.pt2414495@sis.hust.edu.vn",
        ),
        (
            "Nguyễn Tiến Lộc",
            "Khoa/Viện chuyên ngành",
            "Đại học Bách khoa Hà Nội",
            "Hà Nội, Việt Nam",
            "loc.nt2414537@sis.hust.edu.vn",
        ),
        (
            "Trần Anh Vũ",
            "Giảng viên hướng dẫn",
            "Đại học Bách khoa Hà Nội",
            "Hà Nội, Việt Nam",
            "vu.trananh@hust.edu.vn",
        ),
    ]
    tbl_auth = doc.add_table(rows=1, cols=3)
    tbl_auth.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_auth.autofit = False
    auth_col_w = Cm(6.0)
    enforce_table_widths(tbl_auth, [auth_col_w, auth_col_w, auth_col_w])
    for idx, (name, dept, org, city, email) in enumerate(authors):
        cell = tbl_auth.rows[0].cells[idx]
        cell.width = auth_col_w
        set_cell_borders(cell, None, None, None, None)
        set_cell_margins(cell, top=20, bottom=60, left=40, right=40)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.08
        p.paragraph_format.space_after = Pt(6)

        r_name = p.add_run(name + "\n")
        r_name.font.name = "Times New Roman"
        r_name.font.size = Pt(11)
        set_east_asia_font(r_name)

        r_dept = p.add_run(f"{dept}\n{org}\n")
        r_dept.italic = True
        r_dept.font.name = "Times New Roman"
        r_dept.font.size = Pt(9.5)
        set_east_asia_font(r_dept)

        r_loc = p.add_run(f"{city}\n{email}")
        r_loc.font.name = "Times New Roman"
        r_loc.font.size = Pt(9.5)
        set_east_asia_font(r_loc)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(4)

    # ==================== CONTINUOUS SECTION BREAK -> 2 COLUMNS ====================
    sec_body = doc.add_section(WD_SECTION.CONTINUOUS)
    sec_body.page_width = Mm(210)
    sec_body.page_height = Mm(297)
    sec_body.top_margin = Mm(19)
    sec_body.bottom_margin = Mm(25)
    sec_body.left_margin = Mm(14.3)
    sec_body.right_margin = Mm(14.3)

    # Explicitly lock 1 column on header section and 2 columns (4.2mm gap = 240 twips) on body section
    set_section_columns(doc.sections[0], num_cols=1)
    set_section_columns(sec_body, num_cols=2, space_twips=240)

    # ==================== ABSTRACT & KEYWORDS (IEEE 9pt Bold / Bold Italic) ====================
    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.first_line_indent = Cm(0.38)
    p_abs.paragraph_format.space_before = Pt(2)
    p_abs.paragraph_format.space_after = Pt(4)
    p_abs.paragraph_format.line_spacing = 1.05

    r_abs_lbl = p_abs.add_run("Abstract")
    r_abs_lbl.bold = True
    r_abs_lbl.italic = True
    r_abs_lbl.font.name = "Times New Roman"
    r_abs_lbl.font.size = Pt(9)
    set_east_asia_font(r_abs_lbl)

    r_abs_dash = p_abs.add_run("—")
    r_abs_dash.bold = True
    r_abs_dash.font.name = "Times New Roman"
    r_abs_dash.font.size = Pt(9)
    set_east_asia_font(r_abs_dash)

    r_abs_body = p_abs.add_run(
        "[Bản nháp chuẩn IEEE — 1 đoạn duy nhất, không dùng ký hiệu toán học hay trích dẫn]: "
        "Nước hoạt hóa plasma (PAW) cho thấy tiềm năng diệt khuẩn cao trong phòng thí nghiệm, "
        "nhưng hiệu lực thực tế trên thực phẩm rắn vẫn còn nhiều khác biệt lớn. "
        "Báo cáo này thực hiện phân tích thống kê thứ cấp trên 22 nghiên cứu độc lập (sàng lọc từ 40 bài báo giai đoạn 2016-2026) "
        "nhằm so sánh mức giảm mật độ vi sinh giữa nhóm huyền phù lỏng hoặc rửa tại chỗ và nhóm thực phẩm rắn xử lý bằng PAW tạo sẵn. "
        "Mỗi nghiên cứu đóng góp một quan sát đại diện để tránh lặp giả; các phương pháp gồm kiểm định Welch, kiểm định chính xác Fisher "
        "và hồi quy đa biến (OLS và Tobit cho dữ liệu bị chặn giới hạn phát hiện) có hiệu chỉnh pH và thời gian tiếp xúc. "
        "Kết quả cho thấy nhóm lỏng và rửa tại chỗ đạt mức giảm trung bình 3.83 log10 CFU, cao hơn nhóm thực phẩm rắn (1.51 log10 CFU) "
        "một lượng 2.31 log10 CFU (p = 0.0017), với tỷ lệ đạt mốc giảm 99.9% lần lượt là 90.9% và 18.2% (p = 0.0019). "
        "Sau khi hiệu chỉnh pH và thời gian tiếp xúc, hiệu lực trên thực phẩm rắn vẫn thấp hơn 2.00 log10 CFU (p = 0.0032). "
        "Kết quả cảnh báo không thể ngoại suy trực tiếp hiệu lực khử khuẩn từ ống nghiệm sang thực phẩm rắn và khẳng định vai trò bắt buộc "
        "của kiểm nghiệm vi sinh trực tiếp."
    )
    r_abs_body.bold = True
    r_abs_body.font.name = "Times New Roman"
    r_abs_body.font.size = Pt(9)
    set_east_asia_font(r_abs_body)

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.first_line_indent = Cm(0.38)
    p_kw.paragraph_format.space_before = Pt(0)
    p_kw.paragraph_format.space_after = Pt(6)
    p_kw.paragraph_format.line_spacing = 1.05

    r_kw_lbl = p_kw.add_run("Keywords—nước hoạt hóa plasma, an toàn vi sinh thực phẩm, phân tích thứ cấp, giới hạn phát hiện, hồi quy đa biến.")
    r_kw_lbl.bold = True
    r_kw_lbl.italic = True
    r_kw_lbl.font.name = "Times New Roman"
    r_kw_lbl.font.size = Pt(9)
    set_east_asia_font(r_kw_lbl)

    # ==================== I. GIỚI THIỆU ====================
    add_heading_1(doc, "I", "GIỚI THIỆU")
    add_guide_note(
        doc,
        "Mục I (~0.75 trang | Ăn điểm Rubric 1: Câu hỏi PECO & Bối cảnh y sinh)",
        "Viết gọn thành 3 đoạn văn nối tiếp nhau (không cần chia mục nhỏ). Nhớ định nghĩa lại các chữ viết tắt (PAW, CFU, RONS, LOD) ở lần đầu xuất hiện trong thân bài theo quy định IEEE.",
    )
    add_bullet_outline(
        doc,
        "Đoạn 1 — Bối cảnh an toàn vi sinh & cơ chế PAW: ",
        "Giới thiệu nhu cầu kiểm soát mầm bệnh thực phẩm (E. coli, Salmonella, S. aureus). Giải thích ngắn cơ chế nước hoạt hóa plasma (PAW): độ axit thấp (pH 2.0–3.5) kết hợp các gốc oxy và nitơ hoạt tính (RONS) phá hủy màng tế bào. Nêu ý nghĩa thực tế của thang đo log10 CFU: mốc giảm ≥ 3.0 log10 tương ứng diệt ≥ 99.9% vi khuẩn.",
    )
    add_bullet_outline(
        doc,
        "Đoạn 2 — Khoảng trống thực tế & 3 bẫy thống kê cần tránh: ",
        "Chỉ ra nghịch lý: thí nghiệm trong huyền phù lỏng/rửa tại chỗ thường đạt 3.0 đến > 6.0 log10 [1], [4], nhưng trên thực phẩm rắn (thịt gà, cá, rau củ) dùng PAW tạo sẵn chỉ đạt −0.01 đến 1.60 log10 [2], [5]. Nêu 3 vấn đề thống kê mà báo cáo này giải quyết: (1) lặp giả (pseudoreplication) khi một bài có hàng chục thí nghiệm; (2) dữ liệu bị chặn phải tại giới hạn phát hiện (LOD); (3) nhiễu do khác biệt pH và thời gian ngâm.",
    )
    add_bullet_outline(
        doc,
        "Đoạn 3 — Câu hỏi nghiên cứu (khung PECO) & Mục tiêu: ",
        "Phát biểu câu hỏi PECO và cặp giả thuyết hai phía (H0 vs. Ha ở mức α = 0.05): trên các hệ thử nghiệm PAW đơn thuần (P), xử lý thực phẩm rắn bằng PAW tạo sẵn (E) có làm giảm mức hạ mật độ vi sinh và tỷ lệ đạt mốc ≥ 3.0 log10 (O) so với huyền phù lỏng/rửa tại chỗ (C) hay không? Chốt 3 mục tiêu gọn: (1) So sánh hiệu lực 2 nhóm; (2) Hồi quy hiệu chỉnh pH và thời gian; (3) Đánh giá sai số dự báo và rủi ro an toàn thực phẩm.",
    )

    # ==================== II. DỮ LIỆU VÀ PHƯƠNG PHÁP THỐNG KÊ ====================
    add_heading_1(doc, "II", "DỮ LIỆU VÀ PHƯƠNG PHÁP THỐNG KÊ")
    add_guide_note(
        doc,
        "Mục II (~1.25 trang | Ăn điểm Rubric 1 & 2: Kiểm toán dữ liệu FAIR + Kế hoạch SAP)",
        "Chia đúng 3 tiểu mục A, B, C (chuẩn IEEE: chữ nghiêng, căn trái). Chỉ giữ các kiểm định cốt lõi, không liệt kê tràn lan hàng chục phép thử trùng lặp.",
    )

    add_heading_2(doc, "A", "Nguồn dữ liệu, sàng lọc và chống lặp giả")
    add_bullet_outline(
        doc,
        "Quy trình sàng lọc minh bạch (40 → 22 bài): ",
        "Thu thập 40 bài báo mở trên OpenAlex (2016–2026). Loại 15 bài kết hợp tác nhân khác (siêu âm, chitosan, điện trường xung...) hoặc thiếu số liệu CFU, và 3 bài chỉ dùng làm tài liệu nền. Tập dữ liệu sạch gồm 22 nghiên cứu độc lập (120 điều kiện PAW đơn thuần), chuẩn hóa kèm mã DOI theo nguyên tắc FAIR.",
    )
    add_bullet_outline(
        doc,
        "Đơn vị suy luận độc lập (1 bài = 1 đại diện): ",
        "Để ngăn bài có 36 điều kiện [2] lấn át bài có 1 điều kiện, phân tích chính lấy đúng 1 quan sát đại diện chuẩn cho mỗi nghiên cứu (ưu tiên PAW mới tạo, đối chứng nước sạch và cấu hình trung tâm). Hai nhóm cân bằng: Nhóm 1 — Huyền phù lỏng/rửa vỏ trứng tại chỗ (n = 11) và Nhóm 2 — Thực phẩm rắn dùng PAW tạo sẵn (n = 11).",
    )

    add_heading_2(doc, "B", "Hệ thống biến số, dữ liệu khuyết và giới hạn phát hiện")
    add_bullet_outline(
        doc,
        "Biến kết cục liên tục và nhị phân: ",
        "Mức giảm mật độ vi sinh Y được xác định theo (1), trong đó N0 và Nt lần lượt là mật độ vi sinh ở mẫu đối chứng và sau xử lý (cùng đơn vị CFU/mL, CFU/g hoặc CFU/trứng); kết cục nhị phân đạt chuẩn khi Y ≥ 3.0.",
    )
    add_ieee_equation(
        doc,
        [
            ("Y", True, False),
            (" = log", False, False),
            ("10", False, True),
            ("(", False, False),
            ("N", True, False),
            ("0", False, True),
            (" / ", False, False),
            ("N", True, False),
            ("t", True, True),
            (")", False, False),
        ],
        "1",
    )
    add_bullet_outline(
        doc,
        "Kiểm toán dữ liệu bị chặn (LOD) và dữ liệu khuyết: ",
        "Ghi nhận trung thực 2/11 bài nhóm lỏng bị chặn phải tại LOD (≥ 4.0 log10 [10] và > 6.0 log10 [12]) — được bảo toàn dưới dạng cận dưới, không gán bằng 0 và không xóa bỏ. Biến pH khuyết ở 6/22 bài (27.3%, bao gồm toàn bộ 3/3 bài thịt, cá, tôm; kiểm định Fisher tỷ lệ khuyết giữa 2 nhóm p = 0.64). Do đó, hồi quy đa biến thực hiện trên N = 16 bài đủ biến.",
    )

    add_heading_2(doc, "C", "Kế hoạch phân tích thống kê (SAP)")
    add_bullet_outline(
        doc,
        "So sánh hai nhóm & kiểm tra giả định: ",
        "Mô tả bằng trung bình ± độ lệch chuẩn (SD) và trung vị (IQR). Kiểm tra phân phối chuẩn bằng Shapiro–Wilk và đồng nhất phương sai bằng Levene. So sánh trung bình trên N = 20 bài không bị chặn bằng Welch's t-test (đối chiếu phi tham số bằng Mann–Whitney U) kèm cỡ ảnh hưởng Cohen's d. So sánh tỷ lệ đạt ≥ 3.0 log10 trên N = 22 bài bằng kiểm định chính xác Fisher. Báo cáo kèm khoảng tin cậy 95% (KTC 95%) và lực kiểm định (power) ở α = 0.05 hai phía.",
    )
    add_bullet_outline(
        doc,
        "Hồi quy đa biến kiểm soát nhiễu: ",
        "Ước lượng mức giảm tiềm ẩn theo (2) để kiểm soát đồng thời pH và thời gian tiếp xúc T (phút), với S = 1 cho thực phẩm rắn dùng PAW tạo sẵn và S = 0 cho nhóm lỏng/tại chỗ:",
    )
    add_ieee_equation(
        doc,
        [
            ("Y", True, False),
            ("i", True, True),
            (" = β", False, False),
            ("0", False, True),
            (" + β", False, False),
            ("1", False, True),
            ("pH", False, False),
            ("i", True, True),
            (" + β", False, False),
            ("2", False, True),
            ("T", True, False),
            ("i", True, True),
            (" + β", False, False),
            ("3", False, True),
            ("S", True, False),
            ("i", True, True),
            (" + ε", False, False),
            ("i", True, True),
        ],
        "2",
    )
    add_bullet_outline(
        doc,
        "Đối chiếu mô hình & đánh giá dự báo thực tế: ",
        "Ước lượng (2) bằng hồi quy Tobit hợp lý cực đại (N = 16, giữ được 2 bài bị chặn LOD) và đối chiếu với OLS dùng sai số chuẩn vững HC3 (N = 14). Kiểm tra độ nhạy khi loại bài bào tử nấm [14]. Cuối cùng, dùng kiểm định chéo bỏ từng bài (LOOCV) tính R2 ngoài mẫu, AUROC và sai số phân loại dương tính giả (FP) / âm tính giả (FN) tại ngưỡng xác suất 0.50.",
    )

    fig_dir = output_path.parent / "figures" / "ieee_cropped"

    # ==================== III. KẾT QUẢ NGHIÊN CỨU ====================
    add_heading_1(doc, "III", "KẾT QUẢ NGHIÊN CỨU")
    add_guide_note(
        doc,
        "Mục III (~1.5 trang | Ăn điểm Rubric 2 & 3: Kết quả có KTC 95%, Power & Đánh giá mô hình)",
        "Trình bày sáng sủa qua 2 Bảng + 4 Hình đơn cột đã cắt gọn. Luôn dẫn chiếu Table I, Fig. 1... trong câu văn trước khi đặt bảng/hình. Mỗi con số chính đều đi theo cặp: Độ lớn chênh lệch + [KTC 95%] + giá trị p.",
    )

    add_heading_2(doc, "A", "Phân bố dữ liệu và chênh lệch hiệu lực giữa hai nhóm")
    add_bullet_outline(
        doc,
        "Thống kê mô tả & giả định phân phối: ",
        "Dẫn chiếu Fig. 1 và Table I. Trên 20 bài không bị chặn, mức giảm chung đạt 2.56 ± 1.73 log10 CFU; dữ liệu không vi phạm phân phối chuẩn (Shapiro–Wilk p = 0.40) và đồng nhất phương sai (Levene p = 0.56). Trong nhóm thực phẩm rắn, 9/11 bài không đạt mốc 3.0 log10 (riêng 3 bài thịt gà, cá, tôm đều dưới 2.5 log10).",
    )

    add_ieee_figure(
        doc,
        1,
        fig_dir / "fig1_phan_bo_22.png",
        8.5,
        "Mức giảm mật độ vi sinh (log10 CFU) của PAW đơn thuần trên 22 nghiên cứu độc lập phân theo nền mẫu. Đường nét đứt dọc đánh dấu ngưỡng 3.0 log10.",
    )

    add_bullet_outline(
        doc,
        "Kết quả kiểm định so sánh nhóm (Mục tiêu 1): ",
        "Nhóm lỏng/tại chỗ đạt trung bình 3.83 ± 1.50 log10, cao hơn nhóm thực phẩm rắn (1.51 ± 1.11 log10) một lượng +2.31 log10 (KTC 95% [1.03, 3.60], Welch p = 0.0017, Cohen's d = 1.78, lực kiểm định 94.7%), minh họa trên Fig. 2. Kiểm định phi tham số Mann–Whitney cho kết quả nhất quán (p = 0.0049). Trên toàn bộ 22 bài (Fig. 3), tỷ lệ đạt ≥ 3.0 log10 là 90.9% (10/11) so với 18.2% (2/11), chênh lệch +72.7 điểm phần trăm (KTC 95% [31.6, 87.8], Fisher p = 0.0019, lực kiểm định 93.6%).",
    )

    add_ieee_table(
        doc,
        "I",
        "THỐNG KÊ MÔ TẢ VÀ SO SÁNH HIỆU QUẢ KHỬ KHUẨN GIỮA HAI NHÓM",
        ["Chỉ số đánh giá", "Lỏng / Tại chỗ", "Thực phẩm rắn", "Chênh lệch [KTC 95%] & p"],
        [
            ["Cỡ mẫu toàn bộ (bị chặn LOD)", "n = 11 (2 bài)", "n = 11 (0 bài)", "N = 22 nghiên cứu độc lập"],
            ["Trung bình ± SD (N = 20)", "3.83 ± 1.50", "1.51 ± 1.11", "+2.31 [1.03, 3.60]; p = 0.0017"],
            ["Trung vị (IQR) (N = 20)", "3.70 (1.78)", "1.26 (1.13)", "Δ = +2.44; MW p = 0.0049"],
            ["Tỷ lệ đạt ≥ 3.0 log10 (N = 22)", "10/11 (90.9%)", "2/11 (18.2%)", "+72.7% [31.6, 87.8]; p = 0.0019"],
        ],
        [Cm(2.5), Cm(1.8), Cm(1.8), Cm(2.5)],
        "Ghi chú: SD là độ lệch chuẩn, IQR là khoảng tứ phân vị, MW là kiểm định Mann–Whitney U. Lực kiểm định đạt > 93% cho cả hai phép so sánh chính.",
    )

    add_ieee_figure(
        doc,
        2,
        fig_dir / "fig2_boxplot_n20.png",
        7.4,
        "So sánh phân bố mức giảm mật độ vi sinh (log10 CFU) giữa nhóm huyền phù/tại chỗ và nhóm thực phẩm rắn ở cấp nghiên cứu không bị chặn (N = 20).",
    )

    add_ieee_figure(
        doc,
        3,
        fig_dir / "fig3_ty_le_3log_n22.png",
        7.4,
        "Tỷ lệ nghiên cứu độc lập đạt ngưỡng khử nhiễm ≥ 3.0 log10 CFU giữa hai nhóm nền mẫu (N = 22, kiểm định chính xác Fisher p = 0.0019).",
    )

    add_heading_2(doc, "B", "Hồi quy đa biến hiệu chỉnh pH và thời gian tiếp xúc")
    add_bullet_outline(
        doc,
        "Kết quả ước lượng mô hình (Mục tiêu 2): ",
        "Dẫn chiếu Table II và Fig. 4. Sau khi giữ cố định độ pH và thời gian tiếp xúc, hệ số của nhóm thực phẩm rắn vẫn âm rõ rệt trong cả mô hình Tobit (β3 = −2.00 log10, KTC 95% [−3.33, −0.67], p = 0.0032, power cục bộ 83.8%) và OLS-HC3 (β3 = −1.72 log10, p = 0.0407).",
    )
    add_bullet_outline(
        doc,
        "Diễn giải biến đồng hành pH & thời gian: ",
        "Hệ số của pH (−0.56, p = 0.38) và thời gian tiếp xúc (+0.027 log10/phút, p = 0.15) chưa đạt ý nghĩa thống kê và có KTC 95% rộng do cỡ mẫu đa biến nhỏ (N = 16). Tuy nhiên, phân tích ghép cặp nội bài như trên thịt gà [2] (E. coli giảm cao hơn S. aureus ở 18/18 cặp, p = 0.0002) và vỏ trứng rửa tại chỗ [4] (ANOVA theo thời gian 30–120 giây, p < 0.0001) cho thấy điều kiện vận hành vẫn tác động rõ trong cùng một hệ thí nghiệm.",
    )

    add_ieee_table(
        doc,
        "II",
        "KẾT QUẢ HỒI QUY ĐA BIẾN MỨC GIẢM VI SINH CẤP NGHIÊN CỨU",
        ["Biến giải thích", "Tobit β [KTC 95%] (N = 16)", "Tobit p", "OLS-HC3 β (p) (N = 14)"],
        [
            ["Hệ số chặn (Intercept)", "5.04 [1.21, 8.88]", "0.0100", "4.53 (0.0595)"],
            ["Độ pH của PAW", "−0.56 [−1.79, 0.67]", "0.3762", "−0.39 (0.6072)"],
            ["Thời gian tiếp xúc (phút)", "0.03 [−0.01, 0.06]", "0.1534", "0.01 (0.8438)"],
            ["Thực phẩm rắn (PAW tạo sẵn)", "−2.00 [−3.33, −0.67]", "0.0032", "−1.72 (0.0407)"],
        ],
        [Cm(2.6), Cm(2.5), Cm(1.3), Cm(2.2)],
        "Ghi chú: Nhóm tham chiếu là huyền phù lỏng/rửa vỏ trứng tại chỗ. Tobit bảo toàn 2 nghiên cứu bị chặn phải tại giới hạn phát hiện.",
    )

    add_ieee_figure(
        doc,
        4,
        fig_dir / "fig4_tobit_n16.png",
        7.8,
        "Mô hình hồi quy Tobit đa biến mức giảm log10 CFU theo độ pH giữa hai nhóm nền mẫu tại thời gian tiếp xúc chuẩn hóa 10 phút (N = 16).",
    )

    add_heading_2(doc, "C", "Kiểm tra độ vững và sai số dự báo ngoài mẫu")
    add_bullet_outline(
        doc,
        "Độ vững của kết luận: ",
        "Khi loại nghiên cứu bào tử nấm A. flavus [14] để chỉ giữ các bài vi khuẩn, kết luận không thay đổi và còn rõ nét hơn (chênh lệch Welch +2.39 log10, p = 0.0033; Tobit β3 = −2.08 log10, p = 0.00075). Khi rút thử lần lượt từng bài khỏi mẫu, hệ số β3 luôn âm có ý nghĩa thống kê (p ≤ 0.0148).",
    )
    add_bullet_outline(
        doc,
        "Khả năng dự báo ngoài mẫu (Mục tiêu 3 — viết gọn 1 đoạn): ",
        "Trên kiểm định chéo LOOCV, sai số dự báo RMSE tăng lên 1.74 log10 (Tobit) và 1.60 log10 (OLS), kéo hệ số R2 ngoài mẫu xuống giá trị âm (−0.47 và −0.24). Đối với phân loại đạt mốc ≥ 3.0 log10, mô hình đạt AUROC = 0.733 nhưng KTC 95% rất rộng [0.417, 1.000] và điểm Brier (0.200) chưa vượt qua mô hình nền chỉ nhìn nhóm mẫu (0.192). Tại ngưỡng xác suất 0.50, mô hình vẫn mắc 1 ca dương tính giả (dự báo đạt 86.2% cho [8] dù thực tế chỉ giảm 0.80 log10) và bỏ sót cả 2 ca âm tính giả trên thực phẩm rắn ([16], [18]).",
    )

    # ==================== IV. BÀN LUẬN ====================
    add_heading_1(doc, "IV", "BÀN LUẬN")
    add_guide_note(
        doc,
        "Mục IV (~1 trang | Ăn điểm Rubric 3, 4 & 5: Ý nghĩa thực tiễn, Giới hạn, Đạo đức CDSS & Tái lập)",
        "Đây là phần biến con số khô khan thành giá trị khoa học. Không lặp lại toàn bộ bảng số liệu; hãy tập trung giải thích TẠI SAO có kết quả đó và HỆ QUẢ thực tế là gì.",
    )

    add_heading_2(doc, "A", "Cơ chế suy giảm hiệu lực và ý nghĩa đối với an toàn thực phẩm")
    add_bullet_outline(
        doc,
        "Giải thích bản chất sinh hóa học: ",
        "Khoảng hụt ~2.0–2.3 log10 trên thực phẩm rắn phản ánh sự tiêu hao nhanh các gốc oxy/nitơ hoạt tính (RONS) khi tiếp xúc với protein, lipid và dịch tiết hữu cơ trên bề mặt thịt, cá, rau củ, kết hợp với cấu trúc khe rãnh mô thực phẩm che chắn vi khuẩn khỏi tác nhân oxy hóa [2], [19].",
    )
    add_bullet_outline(
        doc,
        "Ý nghĩa hỗ trợ quyết định & cảnh báo rủi ro dương tính giả: ",
        "Kết quả chứng minh không thể lấy số liệu diệt khuẩn 99.99% trong ống nghiệm để công bố hiệu lực cho quy trình rửa thực phẩm rắn. Trong an toàn sinh học, lỗi dương tính giả (đánh giá nhầm lô thực phẩm chưa đạt thành an toàn) nguy hiểm trực tiếp cho người tiêu dùng; lỗi âm tính giả trên tầng thực phẩm rắn lại làm bỏ sót các cấu hình hiệu quả trên rau quả [16], [18].",
    )
    add_bullet_outline(
        doc,
        "Định hướng công nghệ PAW tại chỗ (in-situ): ",
        "Việc cả 2 nghiên cứu rửa vỏ trứng ngay trong buồng đang phóng điện [4], [7] đều vượt 3.6 log10 gợi mở rằng chế độ tạo PAW tại chỗ (cung cấp liên tục các gốc hoạt tính thời gian sống ngắn) là hướng nghiên cứu tiềm năng hơn so với dùng PAW pha sẵn.",
    )

    add_heading_2(doc, "B", "Giới hạn nghiên cứu, đạo đức triển khai và tính tái lập")
    add_bullet_outline(
        doc,
        "Ba giới hạn thống kê cần lưu ý: ",
        "(1) Cỡ mẫu cấp nghiên cứu nhỏ (N = 22, hồi quy N = 16) làm giảm lực kiểm định đối với biến pH và thời gian; (2) Khuyết pH ở cả 3 bài đạm động vật khiến mô hình đa biến chỉ khái quát được cho nhóm thực phẩm thực vật; (3) Hiện tượng đồng biến giữa loại nền mẫu và phương thức tạo PAW cùng sự thiếu hụt dữ liệu RONS/ORP (> 45% bài không báo cáo).",
    )
    add_bullet_outline(
        doc,
        "Đạo đức ứng dụng (Human-in-the-loop) & Tính tái lập mở: ",
        "Khẳng định mô hình thống kê chỉ đóng vai trò hỗ trợ xây dựng giả thuyết, tuyệt đối không thay thế kiểm nghiệm vi sinh trực tiếp có giám sát chuyên môn trước khi xuất lô. Nêu gọn 1–2 câu dẫn tới kho lưu trữ chuẩn hóa của dự án (dữ liệu CSV, từ điển biến, mã nguồn Python với random_seed = 42, sổ đối chiếu tuyên bố và bản khai báo minh bạch sử dụng AI) để đảm bảo tái lập 100%.",
    )

    # ==================== V. KẾT LUẬN ====================
    add_heading_1(doc, "V", "KẾT LUẬN")
    add_body_para(
        doc,
        "[Đoạn mẫu gợi ý — viết gọn 1 đoạn 4–5 câu]: Phân tích thứ cấp trên 22 nghiên cứu độc lập khẳng định nước hoạt hóa plasma tạo sẵn xử lý trên thực phẩm rắn có hiệu quả khử khuẩn thấp hơn đáng kể so với môi trường huyền phù lỏng hoặc rửa tại chỗ (+2.31 log10 CFU, p = 0.0017; tỷ lệ đạt mốc ≥ 3.0 log10 là 18.2% so với 90.9%, p = 0.0019). Mức suy giảm hiệu lực khoảng 2.00 log10 CFU trên thực phẩm rắn vẫn duy trì ý nghĩa thống kê sau khi hiệu chỉnh độ pH và thời gian tiếp xúc (p = 0.0032). Tuy nhiên, khả năng dự báo ngoài mẫu cho nghiên cứu mới còn hạn chế (R2 âm) do cỡ mẫu nhỏ và thiếu hụt thông số hóa lý chuẩn hóa. Các nghiên cứu thực nghiệm tiếp theo cần báo cáo đầy đủ pH, ORP, thành phần RONS, thử nghiệm đối chứng trực tiếp chế độ PAW tại chỗ và duy trì kiểm nghiệm vi sinh bắt buộc trong đánh giá an toàn thực phẩm.",
    )

    # ==================== ACKNOWLEDGMENT ====================
    add_heading_5_component(doc, "ACKNOWLEDGMENT")
    add_body_para(
        doc,
        "Nhóm tác giả trân trọng cảm ơn TS. Trần Anh Vũ (Đại học Bách khoa Hà Nội) đã định hướng phương pháp luận trong học phần Phương pháp thống kê và dữ liệu y sinh. Công cụ trí tuệ nhân tạo được sử dụng hỗ trợ rà soát mã nguồn và biên tập ngôn ngữ theo đúng bản khai báo minh bạch trong kho lưu trữ dự án; nhóm tác giả trực tiếp kiểm chứng 100% số liệu gốc và chịu trách nhiệm hoàn toàn về nội dung khoa học.",
    )

    # ==================== REFERENCES ====================
    add_heading_5_component(doc, "REFERENCES")
    add_guide_note(
        doc,
        "Quy tắc trích dẫn chuẩn IEEE (Rất dễ mất điểm nếu viết sai)",
        "Đánh số [1], [2] theo thứ tự xuất hiện trong bài. Trong câu văn chỉ viết 'trong [2]', không viết 'tài liệu [2]'. Dưới 6 tác giả phải liệt kê ĐỦ TÊN tất cả tác giả (không viết tắt et al.); từ 6 tác giả trở lên mới ghi Tên tác giả đầu + et al.",
    )

    sample_refs = [
        'J. Shen et al., "Bactericidal effects against S. aureus and physicochemical properties of plasma activated water stored at different temperatures," Sci. Rep., vol. 6, Art. no. 28505, 2016, doi: 10.1038/srep28505.',
        'T. Royintarat, E. H. Choi, D. Boonyawan, P. Seesuriyachan, and W. Wattanutchariya, "Chemical-free and synergistic interaction of ultrasound combined with plasma-activated water (PAW) to enhance microbial inactivation in chicken meat and skin," Sci. Rep., vol. 10, Art. no. 1559, 2020, doi: 10.1038/s41598-020-58199-w.',
        'C.-M. Lin et al., "The optimization of plasma-activated water treatments to inactivate Salmonella Enteritidis (ATCC 13076) on shell eggs," Foods, vol. 8, no. 10, Art. no. 520, 2019, doi: 10.3390/foods8100520.',
        'M. R. Vaka et al., "Towards the next-generation disinfectant: Composition, storability and preservation potential of plasma activated water on baby spinach leaves," Foods, vol. 8, no. 12, Art. no. 692, 2019, doi: 10.3390/foods8120692.',
        '[Điền tiếp các tài liệu còn lại từ danh mục 22 bài báo dữ liệu gốc theo đúng mẫu IEEE ở trên...]',
    ]
    for i, ref in enumerate(sample_refs, start=1):
        add_ieee_reference(doc, i, ref)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    print(f"Saved IEEE Word outline to: {output_path}")


if __name__ == "__main__":
    out = Path(r"c:\Users\ptg2k\.gemini\antigravity\scratch\PPTK_PAW\reports\Suon_Bao_Cao_IEEE_PAW_HUST.docx")
    build_ieee_outline(out)
