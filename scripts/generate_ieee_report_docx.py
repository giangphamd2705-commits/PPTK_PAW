# -*- coding: utf-8 -*-
"""
Generate the complete IEEE Conference A4 two-column Word (.docx) final report
for the PAW Biomedical Statistics project (HUST), following the approved outline
and blader/humanizer v5.0.2 prose guidelines.
"""

import re
from pathlib import Path
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Mm, Pt


TOKEN_PATTERN = re.compile(r"(\*[^*]+\*|_\{[^}]+\}|\^\{[^}]+\})")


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


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn("w:cantSplit")) is None:
        trPr.append(OxmlElement("w:cantSplit"))


def set_row_tbl_header(row):
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn("w:tblHeader")) is None:
        trPr.append(OxmlElement("w:tblHeader"))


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
    """Explicitly sets tblW, tblLayout=fixed, tblGrid, and tcW so Word never overflows columns."""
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
    for old in tcPr.findall(qn("w:tcMar")):
        tcPr.remove(old)
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_rich_runs(paragraph, text: str, font_size_pt: float = 10.0, bold: bool = False, italic: bool = False):
    """Render plain text with inline *italic*, _{subscript}, and ^{superscript} markup."""
    parts = TOKEN_PATTERN.split(text)
    for part in parts:
        if not part:
            continue
        is_it = italic
        is_sub = False
        is_sup = False
        content = part
        if part.startswith("*") and part.endswith("*") and len(part) >= 2:
            content = part[1:-1]
            is_it = True
        elif part.startswith("_{") and part.endswith("}"):
            content = part[2:-1]
            if content.startswith("*") and content.endswith("*") and len(content) >= 2:
                content = content[1:-1]
                is_it = True
            is_sub = True
        elif part.startswith("^{") and part.endswith("}"):
            content = part[2:-1]
            if content.startswith("*") and content.endswith("*") and len(content) >= 2:
                content = content[1:-1]
                is_it = True
            is_sup = True
        run = paragraph.add_run(content)
        run.font.name = "Times New Roman"
        run.font.size = Pt(font_size_pt)
        run.bold = bold
        run.italic = is_it
        if is_sub:
            run.font.subscript = True
        if is_sup:
            run.font.superscript = True
        set_east_asia_font(run)


def add_body_para(doc: Document, text: str, first_indent_cm: float = 0.38):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(first_indent_cm)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.05
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_rich_runs(p, text, font_size_pt=10.0)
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
    set_row_cant_split(row)
    for idx, w in enumerate(col_widths):
        cell = row.cells[idx]
        cell.width = w
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_borders(cell, None, None, None, None)
        set_cell_margins(cell, top=35, bottom=35, left=20, right=20)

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
    # Table title ABOVE table (8pt centered small caps per IEEE), glued to table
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

    # Header row: never split, keep with next data row
    hdr_row = tbl.rows[0]
    set_row_cant_split(hdr_row)
    set_row_tbl_header(hdr_row)
    for j, h_text in enumerate(headers):
        cell = hdr_row.cells[j]
        cell.width = col_widths[j]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_borders(
            cell,
            top=("double", 6, "000000"),
            bottom=("single", 6, "000000"),
            left=None,
            right=None,
        )
        set_cell_margins(cell, top=42, bottom=42, left=45, right=45)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.keep_with_next = True
        add_rich_runs(p, h_text, font_size_pt=8.0, bold=True)

    for i, r_data in enumerate(rows_data):
        is_last = i == len(rows_data) - 1
        row = tbl.rows[i + 1]
        set_row_cant_split(row)
        for j, val in enumerate(r_data):
            cell = row.cells[j]
            cell.width = col_widths[j]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_borders(
                cell,
                top=None,
                bottom=("single", 8, "000000") if is_last else None,
                left=None,
                right=None,
            )
            set_cell_margins(cell, top=32, bottom=32, left=45, right=45)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            # Glue entire table + footnote together so table NEVER splits across columns/pages
            if (not is_last) or bool(footnote):
                p.paragraph_format.keep_with_next = True
            add_rich_runs(p, val, font_size_pt=8.0)

    if footnote:
        p_fn = doc.add_paragraph()
        p_fn.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_fn.paragraph_format.space_before = Pt(2)
        p_fn.paragraph_format.space_after = Pt(5)
        p_fn.paragraph_format.line_spacing = 1.03
        add_rich_runs(p_fn, footnote, font_size_pt=7.5, italic=True)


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
    add_rich_runs(p_cap, f"Fig. {fig_num}. {caption_text}", font_size_pt=8.0)


def add_ieee_reference(doc: Document, idx: int, ref_text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(0.58)
    p.paragraph_format.first_line_indent = Cm(-0.58)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(0.58), WD_TAB_ALIGNMENT.LEFT)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.02

    add_rich_runs(p, f"[{idx}]\t{ref_text}", font_size_pt=8.0)
    return p


def verify_citations_and_prose(body_paragraphs: list, total_refs: int):
    """Automated IEEE citation order, coverage, and residue audit."""
    full_text = "\n".join(body_paragraphs)

    # 1. Check no outline / chatbot residue
    forbidden_phrases = [
        "[Gợi ý", "[Bản nháp", "[Đoạn mẫu", "[Điền tiếp",
        "tài liệu [", "bài báo [",
        "không chỉ", "đóng vai trò then chốt", "bức tranh toàn cảnh",
        "cần lưu ý rằng", "điều đáng chú ý", "—",
    ]
    for phrase in forbidden_phrases:
        if phrase in full_text:
            raise AssertionError(f"Audit failed: forbidden phrase/dash found in body: {phrase!r}")

    # 2. Check citation sequential first-appearance order & full 1..22 coverage
    cite_token_re = re.compile(r"\[(\d+)\](?:\s*[–-]\s*\[(\d+)\])?")
    seen = []
    seen_set = set()
    for match in cite_token_re.finditer(full_text):
        start = int(match.group(1))
        end = int(match.group(2)) if match.group(2) else start
        for n in range(start, end + 1):
            if n not in seen_set:
                seen_set.add(n)
                seen.append(n)

    expected = list(range(1, total_refs + 1))
    if seen != expected:
        raise AssertionError(
            f"IEEE citation order/coverage mismatch!\nExpected: {expected}\nObserved first-appearance: {seen}"
        )
    print(f"Citation audit PASSED: all {total_refs} references cited in strict ascending IEEE order.")


def build_ieee_report(output_path: Path):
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
    set_row_cant_split(tbl_auth.rows[0])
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

    set_section_columns(doc.sections[0], num_cols=1)
    set_section_columns(sec_body, num_cols=2, space_twips=240)

    # ==================== ABSTRACT & KEYWORDS ====================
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

    abstract_text = (
        "Nước hoạt hóa plasma (PAW) khử khuẩn mạnh trong phòng thí nghiệm, nhưng hiệu lực trên thực phẩm rắn "
        "biến động rộng và thường thấp hơn nhiều. Báo cáo này phân tích thống kê thứ cấp 22 nghiên cứu độc lập "
        "(sàng lọc từ 40 bài báo giai đoạn 2016–2026) để so sánh mức giảm mật độ vi sinh giữa nhóm huyền phù lỏng "
        "hoặc rửa tại chỗ và nhóm thực phẩm rắn dùng PAW tạo sẵn. Mỗi nghiên cứu chỉ đóng góp một quan sát đại diện "
        "nhằm tránh lặp giả. Nhóm sử dụng kiểm định Welch, kiểm định chính xác Fisher và hồi quy đa biến "
        "(OLS và Tobit cho dữ liệu bị chặn giới hạn phát hiện) có hiệu chỉnh pH và thời gian tiếp xúc. "
        "Nhóm lỏng và rửa tại chỗ đạt mức giảm trung bình 3.83 log10 CFU, cao hơn nhóm thực phẩm rắn "
        "(1.51 log10 CFU) một lượng 2.31 log10 CFU (p = 0.0017), với tỷ lệ đạt mốc giảm 99.9% lần lượt là 90.9% "
        "và 18.2% (p = 0.0019). Sau khi hiệu chỉnh pH và thời gian tiếp xúc, hiệu lực trên thực phẩm rắn vẫn thấp "
        "hơn 2.00 log10 CFU (p = 0.0032), trong khi sai số dự báo điểm ngoài mẫu cho nghiên cứu mới còn cao (R2 âm). "
        "Không thể ngoại suy trực tiếp hiệu lực diệt khuẩn từ ống nghiệm sang thực phẩm rắn, và kiểm nghiệm vi sinh "
        "trực tiếp vẫn bắt buộc trước khi áp dụng thực tế."
    )
    r_abs_body = p_abs.add_run(abstract_text)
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

    r_kw = p_kw.add_run(
        "Keywords—nước hoạt hóa plasma, an toàn vi sinh thực phẩm, phân tích thứ cấp, giới hạn phát hiện, hồi quy đa biến."
    )
    r_kw.bold = True
    r_kw.italic = True
    r_kw.font.name = "Times New Roman"
    r_kw.font.size = Pt(9)
    set_east_asia_font(r_kw)

    # Collect body prose for automated audit
    body_prose = []

    def emit_para(text: str):
        body_prose.append(text)
        add_body_para(doc, text)

    # ==================== I. GIỚI THIỆU ====================
    add_heading_1(doc, "I", "GIỚI THIỆU")

    emit_para(
        "Kiểm soát các mầm bệnh truyền qua thực phẩm như *Escherichia coli*, *Salmonella* spp. và "
        "*Staphylococcus aureus* trên thịt, thủy sản, trứng vỏ và rau quả ăn sống thường dựa vào dung dịch clo, "
        "nhưng hóa chất này dễ tạo phụ phẩm khử trùng gốc halogen. Nước hoạt hóa plasma (PAW) sinh ra khi "
        "phóng điện plasma lạnh ở áp suất khí quyển tiếp xúc với nước sạch, làm hạ độ pH xuống khoảng 2.0–3.5 "
        "và tạo hỗn hợp các gốc oxy, nitơ hoạt tính (RONS) gồm H_{2}O_{2}, O_{3}, NO_{2}^{-}, NO_{3}^{-} và "
        "ONOOH [1]. Ở độ axit này, các gốc oxy hóa phá vỡ màng tế bào và bất hoạt vi sinh vật mà không để lại "
        "dư lượng clo. Vì mật độ vi sinh ban đầu trên mẫu thử thường nằm ở bậc 10^{5}–10^{7} đơn vị hình thành "
        "khuẩn lạc (CFU), hiệu lực khử khuẩn được tính theo thang log_{10} CFU: giảm 1.0 log_{10} tương ứng "
        "diệt 90% vi khuẩn, 2.0 log_{10} diệt 99%, còn ngưỡng ≥ 3.0 log_{10} (diệt ≥ 99.9%) là mốc khử nhiễm "
        "có ý nghĩa thực hành trong chế biến thực phẩm."
    )
    emit_para(
        "Thực nghiệm giai đoạn 2016–2026 lại cho thấy chênh lệch lớn giữa ống nghiệm và thực phẩm rắn. "
        "Trên thịt gà ngâm PAW tạo sẵn trong [2], mức giảm mật độ vi sinh trung bình chỉ dưới 0.25 log_{10} CFU/g, "
        "trong khi thí nghiệm huyền phù lỏng ở [1], [3] hay rửa vỏ trứng trực tiếp trong buồng phóng điện ở [4] "
        "thường đạt từ 3.0 đến trên 6.0 log_{10}. Kết quả trên lá rau bina dùng PAW tạo sẵn trong [5] cũng chỉ "
        "quanh 1.00 log_{10}. Khi tổng hợp số liệu thứ cấp để lượng hóa khoảng cách này, ba vấn đề thống kê dễ "
        "làm sai lệch kết luận: (1) lặp giả (*pseudoreplication*) nếu gộp hàng chục dòng thí nghiệm của cùng một "
        "bài báo như các quan sát độc lập; (2) dữ liệu bị chặn phải tại giới hạn phát hiện (LOD) khi vi khuẩn "
        "giảm xuống dưới ngưỡng đếm đĩa thạch, gây thiên kiến cắt cụt nếu bị xóa bỏ hoặc gán cứng cận dưới; và "
        "(3) nhiễu do khác biệt pH cùng thời gian tiếp xúc giữa các nghiên cứu."
    )
    emit_para(
        "Câu hỏi nghiên cứu đặt ra theo khung PECO như sau: trên các hệ thử nghiệm dùng PAW vật lý đơn thuần (P), "
        "xử lý thực phẩm rắn bằng PAW tạo sẵn (E) có làm giảm mức hạ mật độ vi sinh và tỷ lệ đạt mốc "
        "≥ 3.0 log_{10} (O) so với huyền phù lỏng hoặc rửa tại chỗ (C) hay không? Cặp giả thuyết hai phía kiểm "
        "định ở mức α = 0.05 gồm giả thuyết không H_{0} (không có khác biệt hiệu lực giữa hai nhóm, và hệ số "
        "nền thực phẩm rắn bằng 0 sau khi hiệu chỉnh pH, thời gian) đối lập với giả thuyết đối H_{a} (có chênh "
        "lệch hiệu lực). Báo cáo giải quyết ba mục tiêu: (1) so sánh mức giảm log_{10} CFU và tỷ lệ đạt mốc "
        "≥ 3.0 log_{10} giữa hai nhóm; (2) ước lượng tác động độc lập của nền thực phẩm rắn sau khi hiệu chỉnh "
        "pH và thời gian tiếp xúc có bảo toàn dữ liệu bị chặn LOD; và (3) đánh giá sai số dự báo ngoài mẫu cùng "
        "rủi ro phân loại đối với an toàn thực phẩm."
    )

    # ==================== II. DỮ LIỆU VÀ PHƯƠNG PHÁP THỐNG KÊ ====================
    add_heading_1(doc, "II", "DỮ LIỆU VÀ PHƯƠNG PHÁP THỐNG KÊ")

    add_heading_2(doc, "A", "Nguồn dữ liệu, sàng lọc và chống lặp giả")
    emit_para(
        "Nhóm truy xuất 40 bài báo toàn văn truy cập mở từ cơ sở dữ liệu OpenAlex giai đoạn 2016–2026 qua hai "
        "đợt tìm kiếm: 26 bài PAW tổng quát ở đợt đầu và 14 bài tập trung vào thực phẩm rắn ở đợt sau. Đọc kiểm "
        "toán trực tiếp từng tệp PDF theo bốn tiêu chí (dùng PAW vật lý, có số liệu log_{10} CFU hoặc phần trăm "
        "giảm quy đổi hợp lệ, tách riêng được nhánh PAW đơn thuần, nhất quán đơn vị) đã loại 15 bài kết hợp tác "
        "nhân khác không tách nhánh được (siêu âm, axit tannic, chitosan, điện trường xung, đệm kiềm TRIS), bài "
        "tổng quan, trùng dữ liệu hoặc thiếu bảng CFU, và tách riêng 3 bài làm tài liệu nền (chỉ có cận chung trên "
        "mô động vật, chỉ số nảy mầm hạt ngày 7 hoặc mâu thuẫn pH nội bộ). Tập dữ liệu sạch gồm 22 nghiên cứu độc "
        "lập [1]–[22] với 120 dòng điều kiện PAW đơn thuần, chuẩn hóa kèm mã định danh số (DOI) theo nguyên tắc "
        "dữ liệu FAIR. Quá trình đối chiếu bảng gốc cũng loại bỏ 8 ô da gà trơn bị nhân bản do lỗi chế bản trong "
        "[2] và 1 dòng dung dịch H_{2}O_{2} pha hóa học mô phỏng trong [6]."
    )
    emit_para(
        "Số điều kiện giữa các bài rất chênh lệch: riêng [2] có 36 điều kiện và [7] có 27 điều kiện, chiếm hơn "
        "nửa tổng số dòng. Nếu gộp toàn bộ 120 dòng vào cùng một kiểm định sẽ phát sinh lặp giả. Để giữ đơn vị "
        "suy luận độc lập (một bài bằng đúng một đại diện), phân tích chính chọn một quan sát chuẩn duy nhất cho "
        "từng nghiên cứu theo thứ tự ưu tiên ấn định trước: PAW mới tạo, đối chứng nước sạch hoặc đệm PBS khi tách "
        "được, và cấu hình trung tâm hoặc tối ưu của tác giả gốc. Hai nhóm so sánh cân bằng 11 so với 11: Nhóm 1 "
        "gồm 9 nghiên cứu huyền phù lỏng ([1], [3], [6], [8]–[12], [14]) và 2 nghiên cứu rửa vỏ trứng tại chỗ "
        "([4], [7]); Nhóm 2 gồm 11 nghiên cứu thực phẩm rắn dùng PAW tạo sẵn, gồm 3 bài trên mô động vật giàu đạm "
        "(thịt gà [2], cá chép [19], tôm thẻ [20]), 6 bài trên nông sản mang hệ vi sinh tự nhiên ([5], [13], [15], "
        "[17], [21], [22]) và 2 bài trên nông sản bề mặt trơn gây nhiễm nhân tạo ([16], [18])."
    )

    add_heading_2(doc, "B", "Hệ thống biến số, dữ liệu khuyết và giới hạn phát hiện")
    emit_para(
        "Biến kết cục liên tục *Y* tính mức giảm mật độ vi sinh theo (1), với *N*_{0} và *N*_{*t*} là mật độ vi "
        "sinh ở mẫu đối chứng và sau xử lý PAW trên cùng đơn vị (CFU/mL, CFU/g hoặc CFU/trứng). Khi bài gốc chỉ "
        "nêu phần trăm giảm hợp lệ (*P* < 100%), mức giảm quy đổi theo *Y* = −log_{10}(1 − *P*/100). Biến kết cục "
        "nhị phân đánh dấu đạt chuẩn khử nhiễm thực tiễn khi *Y* ≥ 3.0 log_{10}, xác định rõ ràng cho cả 22 nghiên cứu."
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
    emit_para(
        "Trong Nhóm 1, có 2/11 nghiên cứu diệt khuẩn vượt giới hạn đếm đĩa thạch nên bị chặn phải tại LOD: "
        "≥ 4.0 log_{10} trong [10] và > 6.0 log_{10} trong [12]. Thay vì xóa bỏ hoặc gán giá trị không phát hiện "
        "bằng 0, phân tích bảo toàn nguyên cận dưới kèm chỉ báo kiểm duyệt phải. Về biến giải thích, độ pH khuyết "
        "ở 6/22 bài (27.3%), gồm 2 bài nhóm lỏng ([3], [11]) và 4 bài nhóm rắn ([2], [13], [19], [20], trong đó "
        "có đủ 3/3 bài thịt gà, cá chép và tôm thẻ). Kiểm định chính xác Fisher cho thấy tỷ lệ khuyết pH giữa hai "
        "nhóm chưa khác biệt (*p* = 0.64). Riêng trong [4], giá trị pH 3.13 lấy từ bảng đặc trưng lý hóa của cùng "
        "cấu hình phóng điện và được kiểm tra độ nhạy loại trừ riêng. Vì vậy, hồi quy đa biến hiệu chỉnh đồng thời "
        "pH và thời gian tiếp xúc thực hiện trên *N* = 16 nghiên cứu đủ biến."
    )

    add_heading_2(doc, "C", "Kế hoạch phân tích thống kê (SAP)")
    emit_para(
        "Mô tả dữ liệu liên tục dùng trung bình ± độ lệch chuẩn (SD) cùng trung vị và khoảng tứ phân vị (IQR). "
        "Kiểm định Shapiro–Wilk kiểm tra phân phối chuẩn và kiểm định Levene đặt tâm tại trung vị kiểm tra đồng "
        "nhất phương sai. Trên *N* = 20 bài không bị chặn LOD, phép thử Welch's *t*-test so sánh trung bình hai "
        "nhóm kèm cỡ ảnh hưởng Cohen's *d*, chạy song hành với kiểm định phi tham số Mann–Whitney *U*. Trên toàn "
        "bộ *N* = 22 bài, phép thử chính xác Fisher so sánh tỷ lệ đạt mốc ≥ 3.0 log_{10}, kết hợp kiểm định vượt "
        "ngưỡng Log-Rank và Tobit 2 nhóm để giữ hai bài bị chặn LOD. Mọi ước lượng chính đi kèm khoảng tin cậy "
        "95% (KTC 95%) và lực kiểm định (*power*) ở α = 0.05 hai phía."
    )
    emit_para(
        "Để kiểm soát đồng thời độ pH và thời gian tiếp xúc *T* (phút), phương trình (2) mô hình hóa mức giảm vi "
        "sinh tiềm ẩn, với *S* = 1 cho thực phẩm rắn dùng PAW tạo sẵn và *S* = 0 cho nhóm lỏng hoặc rửa tại chỗ:"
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
    emit_para(
        "Hồi quy Tobit hợp lý cực đại (Tobit MLE) ước lượng (2) trên *N* = 16 bài nhằm giữ trọn 2 bài bị chặn "
        "LOD ([10], [12]), đối chiếu với hồi quy bình phương tối thiểu thông thường (OLS) dùng sai số chuẩn vững "
        "HC3 trên *N* = 14 bài không bị chặn (kèm kiểm tra đa cộng tuyến VIF, chuẩn phần dư Shapiro–Wilk và đồng "
        "nhất phương sai Breusch–Pagan). Các phép kiểm tra độ nhạy gồm loại bài bào tử nấm *Aspergillus flavus* "
        "[14], loại bài dùng pH chuyển bảng [4], loại bản thảo tiền công bố [3], hoán đổi đại diện ở 4–6 bài, tách "
        "riêng tập đối chứng nước/PBS và kiểm định rút từng bài (*Leave-One-Study-Out*, LOSO). Cuối cùng, kiểm "
        "định chéo bỏ từng bài (LOOCV) đo sai số dự báo ngoài mẫu bằng căn bậc hai sai số toàn phương trung bình "
        "(RMSE), hệ số *R*^{2} ngoài mẫu, diện tích dưới đường cong ROC (AUROC), điểm Brier và số ca dương tính "
        "giả (FP), âm tính giả (FN) tại ngưỡng xác suất 0.50. Toàn bộ mã nguồn chạy trên Python 3.11 với hạt giống "
        "cố định random_seed = 42."
    )

    fig_dir = output_path.parent / "figures" / "ieee_cropped"

    # ==================== III. KẾT QUẢ NGHIÊN CỨU ====================
    add_heading_1(doc, "III", "KẾT QUẢ NGHIÊN CỨU")

    add_heading_2(doc, "A", "Phân bố dữ liệu và chênh lệch hiệu lực giữa hai nhóm")
    emit_para(
        "Trên 20 nghiên cứu không bị chặn LOD, mức giảm mật độ vi sinh chung đạt trung bình 2.56 ± 1.73 "
        "log_{10} CFU (trung vị 2.75, IQR 2.50, biên độ −0.01 đến 6.00 log_{10}). Phân phối chưa vi phạm giả định "
        "chuẩn (Shapiro–Wilk *p* = 0.40) và giữ đồng nhất phương sai giữa hai nhóm (Levene *p* = 0.56). Xếp hạng "
        "22 nghiên cứu trên Fig. 1 cho thấy hai nhóm tách lớp: 9/11 bài thực phẩm rắn nằm dưới đường ngưỡng "
        "3.0 log_{10}, và cả 3 bài trên mô động vật giàu đạm (thịt gà [2]: 0.18, cá chép [19]: −0.01, tôm thẻ "
        "[20]: 2.49 log_{10}) đều dưới 2.5 log_{10}."
    )

    add_ieee_figure(
        doc,
        1,
        fig_dir / "fig1_phan_bo_22.png",
        8.5,
        "Mức giảm mật độ vi sinh (log_{10} CFU) của PAW đơn thuần trên 22 nghiên cứu độc lập phân theo nền mẫu. "
        "Đường nét đứt dọc đánh dấu ngưỡng 3.0 log_{10}.",
    )

    emit_para(
        "Trên tập không bị chặn *N* = 20 (Table I, Fig. 2), nhóm huyền phù lỏng và rửa tại chỗ đạt mức giảm trung "
        "bình 3.83 ± 1.50 log_{10} CFU, cao hơn nhóm thực phẩm rắn dùng PAW tạo sẵn (1.51 ± 1.11 log_{10}) một "
        "lượng +2.31 log_{10} (KTC 95% [1.03, 3.60], Welch *t* = 3.84, *p* = 0.0017, Cohen's *d* = 1.78, lực kiểm "
        "định 94.7%). Kiểm định phi tham số Mann–Whitney *U* cho kết quả nhất quán về trung vị (3.70 so với "
        "1.26 log_{10}, chênh +2.44 log_{10}, *p* = 0.0049). Khi đưa cả hai nghiên cứu chạm trần LOD ([10], [12]) "
        "vào tập *N* = 22, khoảng cách giữa hai nhóm còn rộng hơn trên kiểm định vượt ngưỡng Log-Rank "
        "(χ^{2} = 14.90, *p* = 0.0001) và Tobit 2 nhóm (β = −2.69 log_{10}, *p* < 0.0001)."
    )

    add_ieee_table(
        doc,
        "I",
        "THỐNG KÊ MÔ TẢ VÀ SO SÁNH HIỆU QUẢ KHỬ KHUẨN GIỮA HAI NHÓM",
        ["Chỉ số đánh giá", "Lỏng / Tại chỗ", "Thực phẩm rắn", "Chênh lệch [KTC 95%] & *p*"],
        [
            ["Cỡ mẫu toàn bộ (bị chặn LOD)", "*n*\u00A0=\u00A011 (2 bài)", "*n*\u00A0=\u00A011 (0 bài)", "*N*\u00A0=\u00A022 nghiên cứu độc lập"],
            ["Trung bình ± SD (*N*\u00A0=\u00A020)", "3.83 ± 1.50", "1.51 ± 1.11", "+2.31 [1.03, 3.60]; *p*\u00A0=\u00A00.0017"],
            ["Trung vị (IQR) (*N*\u00A0=\u00A020)", "3.70 (1.78)", "1.26 (1.13)", "Δ = +2.44; MW *p*\u00A0=\u00A00.0049"],
            ["Tỷ lệ đạt ≥ 3.0 log_{10} (*N*\u00A0=\u00A022)", "10/11 (90.9%)", "2/11 (18.2%)", "+72.7% [31.6, 87.8]; *p*\u00A0=\u00A00.0019"],
        ],
        [Cm(2.65), Cm(1.72), Cm(1.73), Cm(2.50)],
        "Ghi chú: SD là độ lệch chuẩn, IQR là khoảng tứ phân vị, MW là kiểm định Mann–Whitney U. Lực kiểm định đạt > 93% cho cả hai phép so sánh chính.",
    )

    add_ieee_figure(
        doc,
        2,
        fig_dir / "fig2_boxplot_n20.png",
        7.2,
        "So sánh phân bố mức giảm mật độ vi sinh (log_{10} CFU) giữa nhóm huyền phù/tại chỗ và nhóm thực phẩm "
        "rắn ở cấp nghiên cứu không bị chặn (*N*\u00A0=\u00A020).",
    )

    emit_para(
        "Ở ngưỡng khử nhiễm thực tiễn ≥ 3.0 log_{10} trên toàn bộ 22 nghiên cứu (Fig. 3), 10/11 bài nhóm lỏng "
        "hoặc rửa tại chỗ đạt chuẩn (90.9%), trong khi nhóm thực phẩm rắn chỉ đạt 2/11 bài (18.2%). Mức chênh "
        "bằng +72.7 điểm phần trăm (KTC 95% [31.6, 87.8], kiểm định chính xác Fisher *p* = 0.0019, Cramér's "
        "*V* = 0.73, lực kiểm định 93.6%). Hai trường hợp hiếm hoi vượt mốc 3.0 log_{10} trong nhóm thực phẩm rắn "
        "đều là nông sản bề mặt trơn gây nhiễm vi khuẩn nhân tạo và ngâm PAW axit mạnh (pH ≤ 2.8) trong 10–15 "
        "phút: dâu tây trong [16] (3.13 log_{10}) và xà lách trong [18] (3.46 log_{10})."
    )

    add_ieee_figure(
        doc,
        3,
        fig_dir / "fig3_ty_le_3log_n22.png",
        7.2,
        "Tỷ lệ nghiên cứu độc lập đạt ngưỡng khử nhiễm ≥ 3.0 log_{10} CFU giữa hai nhóm nền mẫu (*N* = 22, kiểm "
        "định chính xác Fisher *p* = 0.0019).",
    )

    add_heading_2(doc, "B", "Hồi quy đa biến hiệu chỉnh pH và thời gian tiếp xúc")
    emit_para(
        "Trên 16 nghiên cứu báo cáo đủ cả pH và thời gian tiếp xúc (9 bài nhóm lỏng/tại chỗ gồm 2 bài LOD và 7 "
        "bài thực phẩm rắn), mô hình Tobit MLE đạt ý nghĩa tổng thể (LR χ^{2}(3) = 11.01, *p* = 0.0117, σ = 1.25). "
        "Sau khi giữ cố định độ pH và thời gian tiếp xúc, hệ số của nhóm thực phẩm rắn vẫn âm ở mức "
        "β_{3} = −2.00 log_{10} (KTC 95% [−3.33, −0.67], Wald *p* = 0.0032, lực kiểm định cục bộ 83.8%; Table II, "
        "Fig. 4). Nếu cắt bỏ hai nghiên cứu bị chặn LOD để chạy OLS với sai số chuẩn vững HC3 (*N* = 14; phần dư "
        "đạt chuẩn với Shapiro–Wilk *p* = 0.47, đồng nhất phương sai Breusch–Pagan *p* = 0.75 và VIF ≤ 1.12), hệ "
        "số nhóm thực phẩm rắn vẫn âm (β_{3} = −1.72 log_{10}, *p* = 0.0407) nhưng bị co về 0 thêm 0.28 log_{10}, "
        "còn lực kiểm định cục bộ tụt từ 83.8% xuống 52.8% do thiên kiến cắt cụt."
    )
    emit_para(
        "Ở cấp liên nghiên cứu (*N* = 16), hệ số của pH (β_{1} = −0.56 log_{10}/đơn vị pH, *p* = 0.3762) và thời "
        "gian tiếp xúc (β_{2} = +0.027 log_{10}/phút, *p* = 0.1534) đều mang đúng chiều hóa lý nhưng chưa đạt ý "
        "nghĩa thống kê và có khoảng tin cậy rộng do cỡ mẫu đa biến nhỏ cùng sự khác nhau giữa các nguồn plasma. "
        "Dù vậy, các thí nghiệm có kiểm soát chặt bên trong từng bài báo cho thấy điều kiện vận hành và đặc tính "
        "sinh học tác động trực tiếp đến mức diệt khuẩn: trên 36 ô thiết kế trực giao L_{9} thịt gà trong [2] "
        "(OLS 5 biến đạt *R*^{2} = 0.908), *E. coli* giảm nhiều hơn *S. aureus* ở cả 18/18 cặp khối (Wilcoxon "
        "*p* = 0.0002); trên vỏ trứng rửa tại chỗ từ 30 đến 120 giây trong [4], mức diệt *Salmonella* Enteritidis "
        "tăng mạnh theo thời gian (ANOVA *p* < 0.0001); còn thiết kế giai thừa hai nhân tố trong [7] ghi nhận "
        "tương tác giữa số đầu phun và thể tích nước (*p* < 0.0001), trong đó 2 đầu phun giữ ổn định hiệu lực ở "
        "bồn 1000 mL khi 1 đầu phun tụt xuống gần 0."
    )

    add_ieee_table(
        doc,
        "II",
        "KẾT QUẢ HỒI QUY ĐA BIẾN MỨC GIẢM VI SINH CẤP NGHIÊN CỨU",
        ["Biến giải thích", "Tobit β [KTC 95%] (*N* = 16)", "Tobit *p*", "OLS-HC3 β (*p*) (*N* = 14)"],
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
        "Mô hình hồi quy Tobit đa biến mức giảm log_{10} CFU theo độ pH giữa hai nhóm nền mẫu tại thời gian tiếp "
        "xúc chuẩn hóa 10 phút (*N* = 16).",
    )

    add_heading_2(doc, "C", "Kiểm tra độ vững và sai số dự báo ngoài mẫu")
    emit_para(
        "Loại bỏ nghiên cứu bào tử nấm *Aspergillus flavus* trong [14] để chỉ giữ các bài vi khuẩn còn làm tăng "
        "nhẹ chênh lệch giữa hai nhóm (Welch +2.39 log_{10}, *p* = 0.0033; Tobit β_{3} = −2.08 log_{10}, "
        "*p* = 0.00075). Kết luận cũng không đổi khi loại bài dùng pH chuyển bảng trong [4] (*N* = 15, Tobit "
        "β_{3} = −1.95 log_{10}, *p* = 0.0081), loại bản thảo tiền công bố trong [3] (Welch *p* = 0.0037), hoán "
        "đổi đại diện ở 4 hoặc 6 bài đa điều kiện (Welch *p* ≤ 0.0046), hay chỉ xét tập con có đối chứng nước vô "
        "trùng và PBS (Welch *p* = 0.029–0.044). Qua toàn bộ 16 vòng rút từng bài (LOSO), hệ số β_{3} của Tobit "
        "giữ dấu âm trong dải hẹp [−2.33, −1.79] với *p* ≤ 0.0148 ở mọi vòng."
    )
    emit_para(
        "Ngược lại, sai số dự báo ngoài mẫu cho một nghiên cứu mới lại cao. Trên kiểm định chéo LOOCV, RMSE lên "
        "tới 1.74 log_{10} với Tobit và 1.60 log_{10} với OLS, đẩy hệ số *R*^{2} ngoài mẫu xuống mức âm (−0.47 "
        "và −0.24). Ở bài toán phân loại đạt mốc ≥ 3.0 log_{10}, mô hình đạt AUROC = 0.733 nhưng KTC 95% trải "
        "rộng từ 0.417 đến 1.000, và điểm Brier (0.200) không tốt hơn mô hình nền chỉ dự báo theo tỷ lệ của hai "
        "nhóm mẫu (0.192). Tại ngưỡng xác suất 0.50, mô hình mắc 1 ca dương tính giả khi dự báo xác suất đạt "
        "chuẩn 86.2% cho [8] (nhánh PAW nhẹ pH 3.50 này thực tế chỉ giảm 0.80 log_{10}) và bỏ sót cả 2 ca âm tính "
        "giả trên thực phẩm rắn trong [16] và [18]."
    )

    # ==================== IV. BÀN LUẬN ====================
    add_heading_1(doc, "IV", "BÀN LUẬN")

    add_heading_2(doc, "A", "Cơ chế suy giảm hiệu lực và ý nghĩa đối với an toàn thực phẩm")
    emit_para(
        "Mức suy giảm 2.0–2.3 log_{10} trên thực phẩm rắn xảy ra trước hết vì tải hữu cơ bề mặt tiêu hao nhanh "
        "các gốc RONS: protein cơ, axit amin tự do, lipid và dịch tiết trên thịt gà [2], cá chép [19] hay rau cắt "
        "tươi khử nhanh H_{2}O_{2}, O_{3} và ONOOH trước khi chúng tiếp cận màng tế bào vi sinh vật. Khe rãnh vi "
        "mô trên mô thực phẩm cùng lớp màng sinh học tự nhiên cũng che chắn cơ học và cản trở khuếch tán của dung "
        "dịch rửa. Hai nghiên cứu thực phẩm rắn hiếm hoi vượt mốc 3.0 log_{10} ([16], [18]) đều là nông sản bề "
        "mặt trơn gây nhiễm vi khuẩn thuần chủng và ngâm trong PAW axit mạnh (pH ≤ 2.8), nơi tải đạm hòa tan và "
        "độ che chắn thấp hơn nhiều so với thịt, thủy sản hay rau mầm mang hệ vi sinh tự nhiên."
    )
    emit_para(
        "Vì khoảng hụt này, không thể lấy kết quả diệt 99.99% trong ống nghiệm để suy ra hiệu lực cho dây chuyền "
        "ngâm rửa thực phẩm rắn bằng PAW pha sẵn. Trong kiểm soát an toàn thực phẩm, hai loại sai số phân loại "
        "mang rủi ro rất khác nhau. Lỗi dương tính giả (tin nhầm một quy trình chưa đạt là an toàn, như các ca "
        "chỉ giảm dưới 1.0 log_{10} trong [2], [8] hoặc [19]) có thể để lọt *Salmonella*, *E. coli* hay "
        "*S. aureus* đến tay người tiêu dùng. Lỗi âm tính giả trên tầng thực phẩm rắn lại dễ khiến cơ sở chế biến "
        "bỏ qua những cấu hình PAW axit mạnh đã đạt hiệu quả trên nông sản bề mặt trơn [16], [18] và tiếp tục "
        "phụ thuộc vào nước clo nồng độ cao."
    )
    emit_para(
        "Cả hai nghiên cứu rửa vỏ trứng ngay trong bể đang phóng điện [4], [7] đều đạt trên 3.6 log_{10} chỉ "
        "trong 60 giây, cao hơn hẳn nhóm dùng PAW pha sẵn. Thay vì dựa vào dung dịch đã lưu trữ vốn suy giảm dần "
        "gốc hoạt tính, chế độ tạo PAW tại chỗ (*in-situ*) cấp bù liên tục các gốc oxy hóa thời gian sống ngắn "
        "như gốc hydroxyl và ONOOH ngay tại bề mặt rửa. Khi mở rộng thể tích bồn, bố trí nhiều đầu phun để tránh "
        "pha loãng [7] hoặc phối hợp thêm tác nhân vật lý nhẹ như siêu âm [2], [15] có cơ sở thực nghiệm tốt hơn "
        "việc ngâm rửa đơn lẻ bằng PAW tạo sẵn."
    )

    add_heading_2(doc, "B", "Giới hạn nghiên cứu, đạo đức triển khai và tính tái lập")
    emit_para(
        "Kết quả hồi quy và dự báo chịu ba giới hạn thống kê chính. Thứ nhất, cỡ mẫu cấp nghiên cứu còn nhỏ "
        "(*N* = 22, tập hồi quy *N* = 16), làm yếu lực kiểm định đối với các biến đồng hành như pH và thời gian "
        "tiếp xúc giữa các bài, đồng thời khiến độ chính xác dự báo ngoài mẫu thấp. Thứ hai, độ pH khuyết ở cả "
        "3/3 nghiên cứu đạm động vật ([2], [19], [20]), nên phương trình hồi quy đa biến *N* = 16 chỉ khái quát "
        "cho nhóm thực phẩm thực vật chứ chưa đại diện cho thịt và thủy sản. Thứ ba, loại nền mẫu đồng biến hoàn "
        "toàn với phương thức tạo PAW trong tập dữ liệu (11/11 bài thực phẩm rắn dùng PAW tạo sẵn, 2/2 bài rửa "
        "tại chỗ đều trên vỏ trứng trơn); thêm vào đó, một nửa số nghiên cứu thiếu thế oxy hóa–khử ORP (11/22) và "
        "59.1% (13/22) không báo cáo bất kỳ nồng độ RONS định lượng nào. Vì vậy, phân tích thứ cấp chưa thể tách "
        "rạch ròi phần suy giảm do nền hữu cơ khỏi phần suy giảm do thiếu gốc sống ngắn nếu chưa có thực nghiệm "
        "đối chứng trực tiếp chế độ tại chỗ trên thịt và rau củ."
    )
    emit_para(
        "Dữ liệu của đề tài hoàn toàn xuất phát từ thí nghiệm vi sinh trên ống nghiệm và thực phẩm thương phẩm, "
        "không liên quan đến đối tượng người hay thông tin định danh cá nhân. Mô hình thống kê chỉ hỗ trợ xây "
        "dựng giả thuyết và cảnh báo sớm khi thiết kế thí nghiệm, không thể thay thế kiểm nghiệm nuôi cấy đếm "
        "khuẩn lạc trực tiếp có chuyên gia vi sinh giám sát trước khi xuất lô. Toàn bộ tệp CSV (bản thô và bản "
        "sạch), từ điển biến số, mã nguồn Python chạy với hạt giống cố định random_seed = 42, sổ đối chiếu tuyên "
        "bố khoa học và bản khai báo sử dụng trí tuệ nhân tạo đều lưu trong kho mã nguồn của dự án để kiểm chứng "
        "và tái lập."
    )

    # ==================== V. KẾT LUẬN ====================
    add_heading_1(doc, "V", "KẾT LUẬN")
    emit_para(
        "Trên 22 nghiên cứu độc lập, PAW tạo sẵn xử lý trên thực phẩm rắn đạt mức giảm vi sinh thấp hơn "
        "2.31 log_{10} CFU so với huyền phù lỏng hoặc rửa tại chỗ (*p* = 0.0017), với tỷ lệ đạt mốc ≥ 3.0 "
        "log_{10} chỉ là 18.2% so với 90.9% (*p* = 0.0019). Sau khi hiệu chỉnh pH và thời gian tiếp xúc bằng mô "
        "hình Tobit bảo toàn dữ liệu bị chặn LOD, khoảng hụt trên thực phẩm rắn vẫn ở mức −2.00 log_{10} CFU "
        "(*p* = 0.0032) và giữ vững qua toàn bộ phép kiểm tra độ nhạy. Dù vậy, sai số dự báo điểm ngoài mẫu cho "
        "nghiên cứu mới còn lớn (*R*^{2} âm) vì cỡ mẫu nhỏ và thiếu thông số hóa lý đồng bộ giữa các phòng thí "
        "nghiệm. Các thực nghiệm tiếp theo cần công bố đầy đủ pH, ORP và nồng độ các gốc RONS, thử nghiệm đối "
        "chứng trực tiếp chế độ PAW tại chỗ trên thịt, thủy sản và rau củ, đồng thời duy trì kiểm nghiệm vi sinh "
        "bắt buộc trước khi ứng dụng."
    )

    # ==================== ACKNOWLEDGMENT ====================
    add_heading_5_component(doc, "ACKNOWLEDGMENT")
    add_body_para(
        doc,
        "Nhóm tác giả trân trọng cảm ơn TS. Trần Anh Vũ (Đại học Bách khoa Hà Nội) đã định hướng phương pháp luận "
        "trong học phần Phương pháp thống kê và dữ liệu y sinh. Công cụ trí tuệ nhân tạo hỗ trợ rà soát mã nguồn "
        "và biên tập ngôn ngữ theo đúng bản khai báo minh bạch trong kho lưu trữ dự án; nhóm tác giả trực tiếp "
        "kiểm chứng toàn bộ số liệu gốc và chịu trách nhiệm hoàn toàn về nội dung khoa học.",
    )

    # ==================== REFERENCES (ALL 22 VERIFIED IEEE FORMAT) ====================
    add_heading_5_component(doc, "REFERENCES")

    references_22 = [
        # [1] P01 — 7 authors (>=6 -> et al.)
        'J. Shen *et al.*, "Bactericidal effects against *S. aureus* and physicochemical properties of plasma activated water stored at different temperatures," *Sci. Rep.*, vol. 6, Art. no. 28505, 2016, doi: 10.1038/srep28505.',
        # [2] P02 — 5 authors (<6 -> list all)
        'T. Royintarat, E. H. Choi, D. Boonyawan, P. Seesuriyachan, and W. Wattanutchariya, "Chemical-free and synergistic interaction of ultrasound combined with plasma-activated water (PAW) to enhance microbial inactivation in chicken meat and skin," *Sci. Rep.*, vol. 10, Art. no. 1559, 2020, doi: 10.1038/s41598-020-58199-w.',
        # [3] P04 — 14 authors (>=6 -> et al.)
        'Z. Wang *et al.*, "Off-site production of plasma-activated water for efficient disinfection: The crucial role of high valence NOx and new chemical pathways," *Water Res.*, vol. 267, Art. no. 122541, 2024, doi: 10.1016/j.watres.2024.122541.',
        # [4] P05 — 6 authors (>=6 -> et al.)
        'C.-M. Lin *et al.*, "The optimization of plasma-activated water treatments to inactivate *Salmonella* Enteritidis (ATCC 13076) on shell eggs," *Foods*, vol. 8, no. 10, Art. no. 520, 2019, doi: 10.3390/foods8100520.',
        # [5] P06 — 7 authors (>=6 -> et al.)
        'M. R. Vaka *et al.*, "Towards the next-generation disinfectant: Composition, storability and preservation potential of plasma activated water on baby spinach leaves," *Foods*, vol. 8, no. 12, Art. no. 692, 2019, doi: 10.3390/foods8120692.',
        # [6] P08 — 7 authors (>=6 -> et al.)
        'P. R. Rotondo *et al.*, "Physicochemical properties of plasma-activated water and associated antimicrobial activity against fungi and bacteria," *Sci. Rep.*, vol. 15, Art. no. 5536, 2025, doi: 10.1038/s41598-025-88369-7.',
        # [7] P10 — 7 authors (>=6 -> et al.)
        'C.-M. Lin *et al.*, "The antibacterial efficacy and mechanism of plasma-activated water against *Salmonella* Enteritidis (ATCC 13076) on shell eggs," *Foods*, vol. 9, no. 10, Art. no. 1491, 2020, doi: 10.3390/foods9101491.',
        # [8] P11 — 2 authors (<6 -> list all)
        'R. Mentheour and Z. Machala, "Coupled antibacterial effects of plasma-activated water and pulsed electric field," *Front. Phys.*, vol. 10, Art. no. 895813, 2022, doi: 10.3389/fphy.2022.895813.',
        # [9] P14 — 7 authors (>=6 -> et al.)
        'H. R. Lee *et al.*, "Antimicrobial effects of microwave plasma-activated water with skin protective effect for novel disinfectants in pandemic era," *Sci. Rep.*, vol. 12, Art. no. 5968, 2022, doi: 10.1038/s41598-022-10009-1.',
        # [10] P15 — 8 authors (>=6 -> et al.)
        'F. S. Miranda *et al.*, "Physicochemical characteristics and antimicrobial efficacy of plasma-activated water produced by an air-operated coaxial dielectric barrier discharge plasma," *Water*, vol. 15, no. 23, Art. no. 4045, 2023, doi: 10.3390/w15234045.',
        # [11] P20 — 5 authors (<6 -> list all)
        'E. Tsoukou, M. Delit, L. Treint, P. Bourke, and D. Boehm, "Distinct chemistries define the diverse biological effects of plasma activated water generated with spark and glow plasma discharges," *Appl. Sci.*, vol. 11, no. 3, Art. no. 1178, 2021, doi: 10.3390/app11031178.',
        # [12] P21 — 6 authors (>=6 -> et al.)
        'S. Simon *et al.*, "Influence of potable water origin on the physicochemical and antimicrobial properties of plasma activated water," *Plasma Chem. Plasma Process.*, vol. 42, pp. 377–393, 2022, doi: 10.1007/s11090-021-10221-3.',
        # [13] P24 — 5 authors (<6 -> list all)
        'Y. Zhai, S. Liu, Q. Xiang, Y. Lyu, and R. Shen, "Effect of plasma-activated water on the microbial decontamination and food quality of thin sheets of bean curd," *Appl. Sci.*, vol. 9, no. 20, Art. no. 4223, 2019, doi: 10.3390/app9204223.',
        # [14] P26 — 6 authors (>=6 -> et al.)
        'Q. Yao *et al.*, "Inhibition of fungal growth and aflatoxin B1 synthesis in *Aspergillus flavus* by plasma-activated water," *Foods*, vol. 12, no. 13, Art. no. 2490, 2023, doi: 10.3390/foods12132490.',
        # [15] P27 — 2 authors (<6 -> list all)
        'E. J. Joe and S. C. Min, "Effects of the integrated treatment of plasma-activated water and ultrasound on the microbial inactivation and quality of radish sprouts," *Food Eng. Prog.*, vol. 30, Art. no. 260008, 2026, doi: 10.13050/foodengprog.260008.',
        # [16] P28 — 2 authors (<6 -> list all)
        'E. Bakla and U. Bağcı, "Effect of plasma activated water on microbiological quality and shelf-life of strawberries," *Int. J. Innov. Approaches Agric. Res.*, vol. 9, no. 2, pp. 46–66, 2025, doi: 10.29329/ijiaar.2025.1321.1.',
        # [17] P29 — 3 authors (<6 -> list all)
        'S. Yoon, I. R. Kwon, and S. C. Min, "Microbial decontamination of mung bean sprouts by washing with plasma-activated water produced using a pilot-scale system," *Food Eng. Prog.*, vol. 30, Art. no. 260009, 2026, doi: 10.13050/foodengprog.260009.',
        # [18] P30 — 4 authors (<6 -> list all)
        'E. Evran, B. G. Dasan, E. K. Tayyarcan, and I. H. Boyaci, "Effect of sequential treatment of plasma activated water and bacteriophage on decontamination of *Salmonella* Typhimurium in lettuce," *Food Bioprocess Technol.*, vol. 17, pp. 3790–3799, 2024, doi: 10.1007/s11947-024-03355-7.',
        # [19] P33 — 4 authors (<6 -> list all)
        'M. Du, B. Hu, M. Zhang, and X. Liu, "Plasma-activated water combined with chitosan–oregano essential oil coating to prolong the shelf life of carp fillets," *Coatings*, vol. 14, no. 10, Art. no. 1306, 2024, doi: 10.3390/coatings14101306.',
        # [20] P35 — 5 authors (<6 -> list all)
        'P. Phan-umong, K. Leksakul, S. Lumyong, J. Kumla, and N. Suwannarach, "Optimization for growth inhibition of microbial in Vannamei white shrimp by plasma activated water," *J. King Mongkut\'s Univ. Technol. North Bangkok*, vol. 33, no. 2, pp. 516–525, 2023, doi: 10.14416/j.kmutnb.2022.09.003.',
        # [21] P37 — 6 authors (>=6 -> et al.)
        'S. Dhungana *et al.*, "Effectiveness of plasma activated water generated by AC gliding arc discharge for bacterial inactivation on strawberries," *Amrit Res. J.*, vol. 6, no. 1, pp. 64–72, 2025, doi: 10.3126/arj.v6i1.87533.',
        # [22] P38 — 4 authors (<6 -> list all)
        'A. Aihaiti, R. Maimaitiyiming, L. Wang, and J. Wang, "Processing of fresh-cut potato using plasma-activated water prepared by decreasing discharge frequency," *Foods*, vol. 12, no. 12, Art. no. 2285, 2023, doi: 10.3390/foods12122285.',
    ]

    verify_citations_and_prose(body_prose, len(references_22))

    for i, ref in enumerate(references_22, start=1):
        add_ieee_reference(doc, i, ref)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    print(f"Saved complete IEEE Word report to: {output_path}")


if __name__ == "__main__":
    out = Path(r"c:\Users\ptg2k\.gemini\antigravity\scratch\PPTK_PAW\reports\Bao_Cao_IEEE_PAW_HUST.docx")
    build_ieee_report(out)
