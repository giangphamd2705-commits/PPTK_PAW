import copy
import io
import os
import re
import sys
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

sys.stdout.reconfigure(encoding="utf-8")

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAW_PATH = os.environ.get(
    "PAW_SOURCE_PPTX",
    r"C:\Users\ptg2k\.gemini\antigravity\brain\d9d60127-af1b-4b1e-8e82-b810871e0a5f\.user_uploaded\media_1797065895224_c8c3c289.pptx",
)
HUST_PATH = os.environ.get(
    "HUST_TEMPLATE_PPTX",
    r"C:\Users\ptg2k\.gemini\antigravity\brain\41d0c736-e65d-46d0-a35f-d53fe9340a7f\.user_uploaded\media_1796693850573_139ecb58.pptx",
)
OUT_PATH = os.path.join(REPO_ROOT, "reports", "Bao_Cao_Thong_Ke_PAW_HUST.pptx")

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"

# HUST Brand Color Palette
C_HUST_RED = RGBColor(0xC0, 0x00, 0x00)      # Official HUST Crimson (#C00000)
C_BURGUNDY = RGBColor(0xA6, 0x19, 0x2E)      # Deep academic crimson for table/card headers
C_DARK_RED = RGBColor(0x88, 0x10, 0x20)      # Pill background inside crimson bar
C_GOLD = RGBColor(0xE0, 0x9B, 0x0E)          # HUST Gold accent (#E09B0E)
C_GOLD_LIGHT = RGBColor(0xFF, 0xDF, 0x8E)    # Soft gold text inside header pill
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_TEXT_DARK = RGBColor(0x1E, 0x1E, 0x1E)
C_TEXT_MUTED = RGBColor(0x5A, 0x5A, 0x5A)
C_CALLOUT_BG = RGBColor(0xFC, 0xF4, 0xF5)
C_CALLOUT_BDR = RGBColor(0xE8, 0xCE, 0xD2)
C_CARD_BG = RGBColor(0xFB, 0xF7, 0xF8)
C_CARD_HDR_BG = RGBColor(0xF5, 0xE8, 0xEA)
C_CARD_BDR = RGBColor(0xE3, 0xCE, 0xD1)
C_ROW_ALT = RGBColor(0xFA, 0xF3, 0xF4)
C_TBL_BDR = "E4D2D5"
C_GOLD_HEX = "E09B0E"
C_BURGUNDY_HEX = "A6192E"

FONT_TITLE = "Segoe UI"
FONT_BODY = "Segoe UI"

SUB_MAP = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
SUP_MAP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789\u2212+")

TOKEN_RE = re.compile(r"(_(?:adj|HC3|ORP|rắn)|[₀₁₂₃₄₅₆₇₈₉]+|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)")


def normalize_math_minus(text):
    """Use proper non-breaking math minus (−) before negative numbers so PowerPoint never splits '-' from digits across lines."""
    return re.sub(r"(?<![A-Za-z0-9])-(?=\d)", "\u2212", text)


def add_rich_runs(p, text, font_name=FONT_BODY, size_pt=13.0, bold=False, italic=False, color=C_TEXT_DARK):
    """Add runs to paragraph `p`, converting Unicode sub/superscripts and `_tag` into native OpenXML baseline shifts."""
    text = normalize_math_minus(text)
    parts = TOKEN_RE.split(text)
    for part in parts:
        if not part:
            continue
        r = p.add_run()
        r.font.name = font_name
        r.font.size = Pt(size_pt)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color

        if part.startswith("_"):
            r.text = part[1:]
            r._r.get_or_add_rPr().set("baseline", "-25000")
        elif part[0] in "₀₁₂₃₄₅₆₇₈₉":
            r.text = part.translate(SUB_MAP)
            r._r.get_or_add_rPr().set("baseline", "-25000")
        elif part[0] in "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺":
            r.text = part.translate(SUP_MAP)
            r._r.get_or_add_rPr().set("baseline", "30000")
        else:
            r.text = part


def clear_placeholders(slide):
    for ph in list(slide.placeholders):
        el = ph._element
        el.getparent().remove(el)


def clone_slide_number(slide, layout):
    for sh in layout.placeholders:
        if sh.placeholder_format.idx == 12:
            slide.shapes._spTree.append(copy.deepcopy(sh._element))
            break


def set_shape_border(shape, rgb_color=None, width_pt=0.75):
    if rgb_color is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = rgb_color
        shape.line.width = Pt(width_pt)


def make_ln_xml(tag_name, hex_color=None, width_pt=0.75):
    ln = etree.Element(f"{{{A_NS}}}{tag_name}")
    if hex_color is None:
        etree.SubElement(ln, f"{{{A_NS}}}noFill")
    else:
        ln.set("w", str(int(round(width_pt * 12700))))
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        sf = etree.SubElement(ln, f"{{{A_NS}}}solidFill")
        clr = etree.SubElement(sf, f"{{{A_NS}}}srgbClr")
        clr.set("val", hex_color)
        prst = etree.SubElement(ln, f"{{{A_NS}}}prstDash")
        prst.set("val", "solid")
    return ln


def style_table_cell(
    cell,
    bg_hex,
    top_bdr=None,
    bot_bdr=None,
    left_bdr=None,
    right_bdr=None,
    pad_lr_in=0.09,
    pad_tb_in=0.05,
    anchor="ctr",
):
    """Apply strict ECMA-376 schema-valid cell borders, fill, padding, and vertical anchor."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for child in list(tcPr):
        tcPr.remove(child)

    tcPr.set("marL", str(int(Inches(pad_lr_in))))
    tcPr.set("marR", str(int(Inches(pad_lr_in))))
    tcPr.set("marT", str(int(Inches(pad_tb_in))))
    tcPr.set("marB", str(int(Inches(pad_tb_in))))
    tcPr.set("anchor", anchor)

    # Order in DrawingML: lnL, lnR, lnT, lnB, then solidFill/noFill
    tcPr.append(make_ln_xml("lnL", *(left_bdr if left_bdr else (None, 0))))
    tcPr.append(make_ln_xml("lnR", *(right_bdr if right_bdr else (None, 0))))
    tcPr.append(make_ln_xml("lnT", *(top_bdr if top_bdr else (None, 0))))
    tcPr.append(make_ln_xml("lnB", *(bot_bdr if bot_bdr else (None, 0))))

    if bg_hex:
        sf = etree.SubElement(tcPr, f"{{{A_NS}}}solidFill")
        clr = etree.SubElement(sf, f"{{{A_NS}}}srgbClr")
        clr.set("val", bg_hex)
    else:
        etree.SubElement(tcPr, f"{{{A_NS}}}noFill")


SLIDE_META = {
    2: ("01  |  Sàng lọc & Mở rộng Kho Nghiên cứu", "DỮ LIỆU & SÀNG LỌC", [PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT]),
    3: ("02  |  Kiến trúc Thống kê 2 Tầng & Dữ liệu Bị chặn", "PHƯƠNG PHÁP THỐNG KÊ", [PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT]),
    4: ("03  |  Phân bố Hiệu lực Khử nhiễm Toàn kho (N = 22)", "THỐNG KÊ MÔ TẢ", None),
    5: ("04  |  Đối chiếu Hai Tầng Nền mẫu & Ghép cặp Khối", "KIỂM ĐỊNH 2 NHÓM", None),
    6: ("05  |  Phân tích Ghép cặp Theo Khối Nội bài (P02 & P10)", "KIỂM ĐỊNH GHÉP CẶP", [PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER]),
    7: ("06  |  So sánh Đa nhóm & Tương tác 2 Nhân tố (P05, P10)", "ANOVA & TƯƠNG TÁC", None),
    8: ("07  |  Mô hình OLS Trực giao & Chẩn đoán Phần dư (P02)", "HỒI QUY TRỰC GIAO", None),
    9: ("08  |  Tương quan Lý hóa & Hồi quy Nội bài (P10 & P05)", "TƯƠNG QUAN & OLS", None),
    10: ("09  |  Đường cong Vượt ngưỡng & Hồi quy Tobit Đa biến", "LOG-RANK & TOBIT MLE", None),
    11: ("10  |  Phân tích Ngưỡng Hiệu lực Khử nhiễm (≥ 3,0 log₁₀)", "BẢNG CHÉO PHÂN LOẠI", None),
    12: ("11  |  Phân tích Độ nhạy & Kiểm chứng Chéo LOSO Toàn kho", "KIỂM ĐỊNH ĐỘ BỀN", [PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER]),
    13: ("12  |  Tổng hợp Bằng chứng & Định hướng Thực nghiệm", "KẾT LUẬN & KHUYẾN NGHỊ", [PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT]),
}


def extract_paw_slide_content(paw_slide):
    """Extract assertion title, table (if any), picture (if any), and bullet paragraphs from a PAW content slide."""
    title_text = ""
    bullets = []
    table_data = None
    col_widths = None
    row_heights = None
    table_font_pt = 10.8
    pic_blob = None
    pic_size_px = None

    for sh in paw_slide.shapes:
        if sh.has_text_frame:
            txt = sh.text_frame.text.strip()
            if not txt or "Phương pháp Thống kê —" in txt:
                continue
            if sh.top < Inches(1.2):
                title_text = txt
            else:
                for p in sh.text_frame.paragraphs:
                    ptxt = p.text.strip()
                    if ptxt:
                        # Strip leading bullet marker '▪' so we can render a styled crimson bullet run
                        ptxt_clean = re.sub(r"^▪\s*", "", ptxt)
                        bullets.append(ptxt_clean)
        elif sh.has_table:
            tbl = sh.table
            col_widths = [c.width / 914400.0 for c in tbl.columns]
            row_heights = [r.height / 914400.0 for r in tbl.rows]
            table_data = []
            for ri, row in enumerate(tbl.rows):
                table_data.append([c.text.strip() for c in row.cells])
                if ri == 0:
                    for p in row.cells[0].text_frame.paragraphs:
                        for r in p.runs:
                            if r.font.size:
                                table_font_pt = round(r.font.size.pt, 1)
                            break
        elif sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            pic_blob = sh.image.blob
            pic_size_px = sh.image.size

    return {
        "assertion": title_text,
        "bullets": bullets,
        "table_data": table_data,
        "col_widths": col_widths,
        "row_heights": row_heights,
        "table_font_pt": table_font_pt,
        "pic_blob": pic_blob,
        "pic_size_px": pic_size_px,
    }


def build_title_slide(prs, layout_title, hust_logo_blob):
    slide = prs.slides.add_slide(layout_title)
    clear_placeholders(slide)
    clone_slide_number(slide, layout_title)

    # 1. Official HUST crest & wordmark at top-left (same position as HUST Slide 2)
    slide.shapes.add_picture(
        io.BytesIO(hust_logo_blob),
        Inches(0.423),
        Inches(0.362),
        width=Inches(3.472),
        height=Inches(1.042),
    )

    # 2. Subtle course category badge beside/below logo
    badge = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.44),
        Inches(1.58),
        Inches(4.55),
        Inches(0.36),
    )
    badge.adjustments[0] = 0.45
    badge.fill.solid()
    badge.fill.fore_color.rgb = C_CALLOUT_BG
    set_shape_border(badge, C_HUST_RED, 1.0)
    tf_b = badge.text_frame
    tf_b.word_wrap = False
    tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_b.margin_left = Inches(0.12)
    tf_b.margin_right = Inches(0.12)
    tf_b.margin_top = 0
    tf_b.margin_bottom = 0
    pb = tf_b.paragraphs[0]
    pb.alignment = PP_ALIGN.CENTER
    add_rich_runs(
        pb,
        "BÁO CÁO PHƯƠNG PHÁP THỐNG KÊ  •  PHÂN TÍCH THỨ CẤP",
        font_name=FONT_TITLE,
        size_pt=10.5,
        bold=True,
        color=C_HUST_RED,
    )

    # 3. Main Research Title (stays left of the crimson halftone arc x <= 10.6 in)
    tb_title = slide.shapes.add_textbox(Inches(0.42), Inches(2.05), Inches(10.25), Inches(1.85))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = Inches(0.02)
    tf_t.margin_right = Inches(0.05)
    tf_t.margin_top = 0
    tf_t.margin_bottom = 0
    pt = tf_t.paragraphs[0]
    pt.line_spacing = 1.12
    add_rich_runs(
        pt,
        "Đánh giá Định lượng Các Yếu tố Lý hóa & Vận hành Quyết định Hiệu quả Bất hoạt Vi sinh vật của Nước Hoạt hóa Plasma (PAW)",
        font_name=FONT_TITLE,
        size_pt=25.5,
        bold=True,
        color=C_HUST_RED,
    )

    # 4. Gold accent bar separating title and subtitle
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.44),
        Inches(3.96),
        Inches(2.40),
        Inches(0.055),
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_GOLD
    set_shape_border(bar, None)

    # 5. Subtitle
    tb_sub = slide.shapes.add_textbox(Inches(0.42), Inches(4.12), Inches(9.85), Inches(0.82))
    tf_s = tb_sub.text_frame
    tf_s.word_wrap = True
    tf_s.margin_left = Inches(0.02)
    tf_s.margin_top = 0
    ps = tf_s.paragraphs[0]
    ps.line_spacing = 1.15
    add_rich_runs(
        ps,
        "Phân tích thứ cấp & Hồi quy kiểm duyệt từ 22 nghiên cứu độc lập sạch (120 điều kiện PAW đơn thuần; N = 20 không bị chặn LOD)",
        font_name=FONT_BODY,
        size_pt=15.5,
        bold=False,
        color=C_TEXT_DARK,
    )

    # 6. Info card for Advisor & Students (compact width clears bottom halftone dots & 'ONE LOVE. ONE FUTURE.')
    info_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.44),
        Inches(5.00),
        Inches(5.85),
        Inches(1.26),
    )
    info_card.adjustments[0] = 0.12
    info_card.fill.solid()
    info_card.fill.fore_color.rgb = C_CARD_BG
    set_shape_border(info_card, C_CALLOUT_BDR, 0.85)

    # Left crimson accent on info card
    info_acc = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.44),
        Inches(5.00),
        Inches(0.07),
        Inches(1.26),
    )
    info_acc.fill.solid()
    info_acc.fill.fore_color.rgb = C_HUST_RED
    set_shape_border(info_acc, None)

    tb_info = slide.shapes.add_textbox(Inches(0.64), Inches(5.07), Inches(5.55), Inches(1.14))
    tf_i = tb_info.text_frame
    tf_i.word_wrap = True
    tf_i.margin_left = 0
    tf_i.margin_top = 0
    tf_i.margin_bottom = 0

    p_gvhd = tf_i.paragraphs[0]
    p_gvhd.space_after = Pt(6)
    add_rich_runs(p_gvhd, "Giảng viên hướng dẫn:  ", FONT_BODY, 14.5, bold=True, color=C_BURGUNDY)
    add_rich_runs(p_gvhd, "TS. Trần Anh Vũ", FONT_BODY, 14.5, bold=True, color=C_TEXT_DARK)

    p_sv1 = tf_i.add_paragraph()
    p_sv1.space_after = Pt(2)
    add_rich_runs(p_sv1, "Sinh viên thực hiện:     ", FONT_BODY, 14.0, bold=True, color=C_BURGUNDY)
    add_rich_runs(p_sv1, "Phạm Trường Giang – 202414495", FONT_BODY, 14.0, bold=False, color=C_TEXT_DARK)

    p_sv2 = tf_i.add_paragraph()
    add_rich_runs(p_sv2, "                                        ", FONT_BODY, 14.0, bold=False, color=C_TEXT_DARK)
    add_rich_runs(p_sv2, "Nguyễn Tiến Lộc – 202414537", FONT_BODY, 14.0, bold=False, color=C_TEXT_DARK)


def build_content_slide(prs, layout_content, paw_idx, data):
    slide = prs.slides.add_slide(layout_content)
    clear_placeholders(slide)
    clone_slide_number(slide, layout_content)

    short_title, badge_label, col_aligns = SLIDE_META[paw_idx]

    # 1. Top Crimson Bar Title (y = 0.00..0.688 in)
    tb_hdr = slide.shapes.add_textbox(Inches(0.40), Inches(0.08), Inches(9.85), Inches(0.53))
    tf_h = tb_hdr.text_frame
    tf_h.word_wrap = False
    tf_h.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_h.margin_left = 0
    tf_h.margin_top = 0
    tf_h.margin_bottom = 0
    ph = tf_h.paragraphs[0]
    add_rich_runs(ph, short_title, FONT_TITLE, 20.5, bold=True, color=C_WHITE)

    # Top-right module pill inside crimson bar
    pill = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(10.38),
        Inches(0.145),
        Inches(2.55),
        Inches(0.39),
    )
    pill.adjustments[0] = 0.48
    pill.fill.solid()
    pill.fill.fore_color.rgb = C_DARK_RED
    set_shape_border(pill, C_GOLD, 1.0)
    tf_p = pill.text_frame
    tf_p.word_wrap = False
    tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_p.margin_left = Inches(0.06)
    tf_p.margin_right = Inches(0.06)
    tf_p.margin_top = 0
    tf_p.margin_bottom = 0
    pp = tf_p.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    add_rich_runs(pp, badge_label, FONT_TITLE, 9.8, bold=True, color=C_GOLD_LIGHT)

    # 2. Verbatim Assertion Callout Banner below Gold Stripe (y = 0.96..1.58 in)
    banner = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.40),
        Inches(0.96),
        Inches(12.53),
        Inches(0.60),
    )
    banner.fill.solid()
    banner.fill.fore_color.rgb = C_CALLOUT_BG
    set_shape_border(banner, C_CALLOUT_BDR, 0.75)

    accent = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.40),
        Inches(0.96),
        Inches(0.065),
        Inches(0.60),
    )
    accent.fill.solid()
    accent.fill.fore_color.rgb = C_HUST_RED
    set_shape_border(accent, None)

    tb_ass = slide.shapes.add_textbox(Inches(0.55), Inches(0.96), Inches(12.30), Inches(0.60))
    tf_a = tb_ass.text_frame
    tf_a.word_wrap = True
    tf_a.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_a.margin_left = 0
    tf_a.margin_right = 0
    tf_a.margin_top = Inches(0.02)
    tf_a.margin_bottom = Inches(0.02)
    pa = tf_a.paragraphs[0]
    ass_pt = 15.2 if len(data["assertion"]) > 98 else 16.0
    add_rich_runs(pa, data["assertion"], FONT_TITLE, ass_pt, bold=True, color=C_TEXT_DARK)

    # 3. Main Content Zone (y = 1.68..6.56 in -> height 4.88 in)
    CONTENT_TOP = 1.68
    CONTENT_H = 4.88
    LEFT_X = 0.40
    LEFT_W = 8.20
    RIGHT_X = 8.82
    RIGHT_W = 4.11

    # 3A. Left Evidence Area (Table or High-Res Chart)
    if data["table_data"] is not None:
        rows_data = data["table_data"]
        n_rows = len(rows_data)
        n_cols = len(rows_data[0])

        orig_total_w = sum(data["col_widths"])
        if paw_idx == 6:
            # Give column 4 ('Paired t / Wilcoxon p') extra width so 't = 11,67 / p = 7,63×10⁻⁶' stays on one line
            scaled_col_w = [2.95, 1.50, 1.50, 2.25]
        else:
            scaled_col_w = [LEFT_W * (cw / orig_total_w) for cw in data["col_widths"]]

        # Compute clean row heights fitting within CONTENT_H (4.88 in)
        orig_total_h = sum(data["row_heights"])
        target_h = min(orig_total_h + 0.12, CONTENT_H)
        if n_rows <= 4:
            target_h = 3.96
        elif n_rows == 5:
            target_h = 4.48
        elif n_rows == 6:
            target_h = 4.68
        else:
            target_h = 4.82

        tbl_top = CONTENT_TOP + (CONTENT_H - target_h) * 0.35 if target_h < 4.3 else CONTENT_TOP
        tbl_shape = slide.shapes.add_table(
            n_rows,
            n_cols,
            Inches(LEFT_X),
            Inches(tbl_top),
            Inches(LEFT_W),
            Inches(target_h),
        )
        tbl = tbl_shape.table

        # Remove built-in PowerPoint blue tableStyleId so our HUST styles apply cleanly
        tblPr = tbl._tbl.tblPr
        if tblPr is not None:
            tblPr.attrib.pop("firstRow", None)
            tblPr.attrib.pop("bandRow", None)
            for ch in list(tblPr):
                if ch.tag.endswith("tableStyleId"):
                    tblPr.remove(ch)

        for ci, cw in enumerate(scaled_col_w):
            tbl.columns[ci].width = Inches(cw)

        hdr_h = target_h / n_rows
        for ri in range(n_rows):
            tbl.rows[ri].height = Inches(hdr_h)

        f_pt = data["table_font_pt"]
        if n_rows >= 8:
            f_pt = 10.0
        elif n_rows == 6:
            f_pt = 10.8
        else:
            f_pt = 11.2

        for ri, row_vals in enumerate(rows_data):
            is_hdr = ri == 0
            is_last = ri == n_rows - 1
            bg_hex = C_BURGUNDY_HEX if is_hdr else ("FFFFFF" if ri % 2 == 1 else "FAF3F4")
            top_bdr = (C_BURGUNDY_HEX, 1.25) if is_hdr else None
            bot_bdr = (
                (C_GOLD_HEX, 1.75)
                if is_hdr
                else ((C_BURGUNDY_HEX, 1.25) if is_last else (C_TBL_BDR, 0.65))
            )

            for ci, val in enumerate(row_vals):
                cell = tbl.cell(ri, ci)
                style_table_cell(
                    cell,
                    bg_hex=bg_hex,
                    top_bdr=top_bdr,
                    bot_bdr=bot_bdr,
                    pad_lr_in=0.09,
                    pad_tb_in=0.04,
                    anchor="ctr",
                )
                tf_c = cell.text_frame
                tf_c.word_wrap = True
                p_c = tf_c.paragraphs[0]
                p_c.text = ""
                p_c.alignment = col_aligns[ci] if col_aligns else PP_ALIGN.LEFT
                p_c.line_spacing = 1.10

                txt_color = C_WHITE if is_hdr else (C_BURGUNDY if (ci == 0 and not is_hdr) else C_TEXT_DARK)
                txt_bold = True if (is_hdr or ci == 0) else False
                add_rich_runs(p_c, val, FONT_BODY, f_pt, bold=txt_bold, color=txt_color)

    elif data["pic_blob"] is not None:
        # Crisp white card container around chart
        chart_card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(LEFT_X),
            Inches(CONTENT_TOP),
            Inches(LEFT_W),
            Inches(CONTENT_H),
        )
        chart_card.adjustments[0] = 0.025
        chart_card.fill.solid()
        chart_card.fill.fore_color.rgb = C_WHITE
        set_shape_border(chart_card, C_CARD_BDR, 0.85)

        px_w, px_h = data["pic_size_px"]
        aspect = px_w / float(px_h)
        pad = 0.09
        max_w = LEFT_W - 2 * pad
        max_h = CONTENT_H - 2 * pad

        if max_w / aspect <= max_h:
            img_w = max_w
            img_h = max_w / aspect
        else:
            img_h = max_h
            img_w = max_h * aspect

        img_x = LEFT_X + (LEFT_W - img_w) / 2.0
        img_y = CONTENT_TOP + (CONTENT_H - img_h) / 2.0
        slide.shapes.add_picture(
            io.BytesIO(data["pic_blob"]),
            Inches(img_x),
            Inches(img_y),
            width=Inches(img_w),
            height=Inches(img_h),
        )

    # 3B. Right Insights Card
    rcard = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(RIGHT_X),
        Inches(CONTENT_TOP),
        Inches(RIGHT_W),
        Inches(CONTENT_H),
    )
    rcard.adjustments[0] = 0.035
    rcard.fill.solid()
    rcard.fill.fore_color.rgb = C_CARD_BG
    set_shape_border(rcard, C_CARD_BDR, 0.85)

    # Card Header Strip
    rhdr = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(RIGHT_X),
        Inches(CONTENT_TOP),
        Inches(RIGHT_W),
        Inches(0.42),
    )
    rhdr.fill.solid()
    rhdr.fill.fore_color.rgb = C_CARD_HDR_BG
    set_shape_border(rhdr, C_CARD_BDR, 0.75)

    # Thin gold bottom line under card header
    rline = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(RIGHT_X),
        Inches(CONTENT_TOP + 0.41),
        Inches(RIGHT_W),
        Inches(0.025),
    )
    rline.fill.solid()
    rline.fill.fore_color.rgb = C_HUST_RED
    set_shape_border(rline, None)

    tf_rh = rhdr.text_frame
    tf_rh.word_wrap = False
    tf_rh.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_rh.margin_left = Inches(0.14)
    tf_rh.margin_top = 0
    tf_rh.margin_bottom = 0
    prh = tf_rh.paragraphs[0]
    add_rich_runs(prh, "ĐIỂM CHÍNH & CHỈ SỐ THỐNG KÊ", FONT_TITLE, 10.8, bold=True, color=C_BURGUNDY)

    # Bullet List inside Right Card
    tb_bul = slide.shapes.add_textbox(
        Inches(RIGHT_X + 0.12),
        Inches(CONTENT_TOP + 0.52),
        Inches(RIGHT_W - 0.24),
        Inches(CONTENT_H - 0.62),
    )
    tf_bul = tb_bul.text_frame
    tf_bul.word_wrap = True
    tf_bul.margin_left = Inches(0.04)
    tf_bul.margin_right = Inches(0.04)
    tf_bul.margin_top = Inches(0.04)
    tf_bul.margin_bottom = Inches(0.04)

    n_bul = len(data["bullets"])
    total_chars = sum(len(b) for b in data["bullets"])
    bul_pt = 12.4 if (n_bul >= 4 or total_chars > 300) else 13.0
    sp_before_pt = 8 if n_bul >= 4 else 11

    for bi, btxt in enumerate(data["bullets"]):
        p_b = tf_bul.paragraphs[0] if bi == 0 else tf_bul.add_paragraph()
        p_b.line_spacing = 1.18
        if bi > 0:
            p_b.space_before = Pt(sp_before_pt)
        p_b.space_after = Pt(3)
        add_rich_runs(p_b, "▪  ", FONT_BODY, bul_pt, bold=True, color=C_HUST_RED)
        add_rich_runs(p_b, btxt, FONT_BODY, bul_pt, bold=False, color=C_TEXT_DARK)

    # 4. Running Deck Caption aligned cleanly under the HUST red footer rule (x = 3.96..11.95 in)
    tb_ftr = slide.shapes.add_textbox(Inches(3.96), Inches(7.04), Inches(8.10), Inches(0.32))
    tf_f = tb_ftr.text_frame
    tf_f.word_wrap = False
    tf_f.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_f.margin_left = 0
    tf_f.margin_top = 0
    tf_f.margin_bottom = 0
    pf = tf_f.paragraphs[0]
    pf.alignment = PP_ALIGN.LEFT
    add_rich_runs(
        pf,
        f"Phương pháp Thống kê — Phân tích thứ cấp & Kiểm duyệt PAW  |  Nội dung {paw_idx - 1}/12",
        FONT_BODY,
        9.5,
        bold=False,
        color=C_TEXT_MUTED,
    )


def build_closing_slide(prs, layout_closing):
    slide = prs.slides.add_slide(layout_closing)
    clear_placeholders(slide)
    clone_slide_number(slide, layout_closing)

    # Right white panel spans roughly x = 4.95..13.0 in
    tb_ty = slide.shapes.add_textbox(Inches(5.45), Inches(2.55), Inches(7.20), Inches(1.20))
    tf_ty = tb_ty.text_frame
    tf_ty.word_wrap = True
    p_ty = tf_ty.paragraphs[0]
    add_rich_runs(p_ty, "THANK YOU !", FONT_TITLE, 54.0, bold=True, color=C_HUST_RED)

    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(5.52),
        Inches(3.82),
        Inches(2.20),
        Inches(0.055),
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_GOLD
    set_shape_border(bar, None)

    tb_sub = slide.shapes.add_textbox(Inches(5.48), Inches(4.05), Inches(7.10), Inches(1.60))
    tf_s = tb_sub.text_frame
    tf_s.word_wrap = True
    p1 = tf_s.paragraphs[0]
    p1.space_after = Pt(10)
    add_rich_runs(
        p1,
        "Trân trọng cảm ơn Thầy và các bạn đã chú ý lắng nghe!",
        FONT_BODY,
        17.0,
        bold=True,
        color=C_TEXT_DARK,
    )
    p2 = tf_s.add_paragraph()
    p2.line_spacing = 1.25
    add_rich_runs(
        p2,
        "GVHD: TS. Trần Anh Vũ\nPhạm Trường Giang (202414495)  •  Nguyễn Tiến Lộc (202414537)",
        FONT_BODY,
        13.5,
        bold=False,
        color=C_TEXT_MUTED,
    )


def main():
    prs_hust = Presentation(HUST_PATH)
    prs_paw = Presentation(PAW_PATH)

    # Grab HUST crest & wordmark image from HUST Slide 2 before removing sample slides
    hust_logo_blob = None
    for sh in prs_hust.slides[1].shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            hust_logo_blob = sh.image.blob
            break
    assert hust_logo_blob is not None, "Could not find HUST logo on template Slide 2"

    # Keep Slide 1 (index 0: HUST Crimson Brand Splash) and remove slides 1..15
    sldIdLst = prs_hust.slides._sldIdLst
    for idx in range(len(sldIdLst) - 1, 0, -1):
        sldId = sldIdLst[idx]
        rId = sldId.rId
        prs_hust.part.drop_rel(rId)
        sldIdLst.remove(sldId)

    layout_title = prs_hust.slide_layouts[0]     # 'Title and Content' (white + right halftone ring)
    layout_content = prs_hust.slide_layouts[1]   # 'Section Header' (crimson top bar + gold line + HUST footer)
    layout_closing = prs_hust.slide_layouts[10]  # 'Content with Caption' (left crimson HUST panel + right white)

    # Slide 2: Project Title Slide (from PAW Slide 1)
    build_title_slide(prs_hust, layout_title, hust_logo_blob)

    # Slides 3..14: 12 Statistical Analysis Slides (from PAW Slides 2..13)
    for paw_idx in range(2, 14):
        paw_slide = prs_paw.slides[paw_idx - 1]
        data = extract_paw_slide_content(paw_slide)
        build_content_slide(prs_hust, layout_content, paw_idx, data)

    # Slide 15: HUST Closing / Thank You Slide
    build_closing_slide(prs_hust, layout_closing)

    prs_hust.save(OUT_PATH)
    print(f"Saved HUST presentation successfully: {OUT_PATH} ({len(prs_hust.slides)} slides)")


if __name__ == "__main__":
    main()
