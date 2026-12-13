from datetime import date
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

from .ui_theme import CATEGORY_COLORS


_WIDTH = 1080
_INK = "#24332C"
_RUPEE_SYMBOL = Path(__file__).resolve().parents[2] / "assets" / "Indian_Rupee_symbol.png"
_PORTRAIT = Path(__file__).resolve().parents[2] / "assets" / "Srila_Prabhupada.jpeg"


def _font(size, bold=False):
    root = Path("C:/Windows/Fonts")
    candidates = (
        root / ("segoeuib.ttf" if bold else "segoeui.ttf"),
        root / ("arialbd.ttf" if bold else "arial.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
        if bold
        else Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf")
        if bold
        else Path("/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf")
        if bold
        else Path("/System/Library/Fonts/Supplemental/Arial.ttf"),
    )
    for candidate in candidates:
        if candidate.is_file():
            return ImageFont.truetype(str(candidate), size=size)
    return ImageFont.load_default(size=size)


def _format_number(value):
    return f"{float(value):,.2f}".rstrip("0").rstrip(".")


def _draw_text(draw, position, text, font, fill=_INK, anchor=None):
    draw.text(position, str(text), font=font, fill=fill, anchor=anchor)


def _fit_font(draw, text, width, size, bold=False):
    while size > 12:
        font = _font(size, bold=bold)
        if draw.textbbox((0, 0), str(text), font=font)[2] <= width:
            return font
        size -= 1
    return _font(size, bold=bold)


def _draw_currency_cell(image, draw, bounds, amount, fill, font, symbol):
    left, top, right, bottom = bounds
    text = f"{float(amount):,.2f}"
    font = _fit_font(draw, text, right - left - 40, font.size, bold=True)
    text_bounds = draw.textbbox((0, 0), text, font=font)
    text_width = text_bounds[2] - text_bounds[0]
    text_height = text_bounds[3] - text_bounds[1]
    symbol_width = max(1, round(symbol.width * text_height / symbol.height))
    icon = symbol.resize((symbol_width, text_height), Image.Resampling.LANCZOS)
    x = round(left + (right - left - symbol_width - 4 - text_width) / 2)
    y = round(top + (bottom - top - text_height) / 2)
    draw.rounded_rectangle(bounds, radius=12, fill=fill)
    image.paste(icon, (x, y), icon)
    _draw_text(draw, (x + symbol_width + 4, y - text_bounds[1]), text, font)


def render_distribution_report_jpeg(report):
    scale = _WIDTH / 785

    def s(value):
        return round(value * scale)

    def box(left, top, right, bottom):
        return tuple(s(v) for v in (left, top, right, bottom))

    rows = report["daily"]
    table_top = 695
    row_height = 49
    table_bottom = table_top + 64 + (len(rows) + 1) * row_height
    progress_top = table_bottom + 38
    donation_top = progress_top + 262
    footer_top = donation_top + 294
    height = footer_top + 83
    image = Image.new("RGB", (_WIDTH, s(height)), "#FFF6E7")
    draw = ImageDraw.Draw(image)

    def text(x, y, value, size, color, bold=False, anchor=None, max_width=None):
        font = _fit_font(draw, value, s(max_width), s(size), bold) if max_width else _font(s(size), bold)
        _draw_text(draw, (s(x), s(y)), value, font, color, anchor)

    def rounded(bounds, fill, radius=14, outline=None, width=1):
        draw.rounded_rectangle(box(*bounds), radius=s(radius), fill=fill, outline=outline, width=s(width))

    def section(y, title):
        font = _font(s(23), True)
        _draw_text(draw, (s(35), s(y)), title, font, maroon)
        title_width = draw.textbbox((0, 0), title, font=font)[2]
        draw.line((s(45) + title_width, s(y + 17), s(750), s(y + 17)), fill="#EFD19A", width=s(1))

    maroon = "#70102B"
    orange = "#BC4904"
    purple = "#5E2E67"
    ink = "#2D2021"
    for x in range(_WIDTH):
        ratio = x / max(_WIDTH - 1, 1)
        color = (round(247 + 8 * ratio), round(112 + 55 * ratio), 0)
        draw.line((x, 0, x, s(250)), fill=color)
    rounded((32, 48, 147, 168), "#FFFFFF", radius=18)
    text(89, 84, "ISKCON", 20, maroon, True, "ma")
    text(89, 113, "SARJAPUR", 11, maroon, True, "ma")
    with Image.open(_PORTRAIT) as source:
        portrait = ImageOps.fit(source.convert("RGB"), (s(105), s(105)), centering=(0.5, 0.3))
    mask = Image.new("L", portrait.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, portrait.width - 1, portrait.height - 1), fill=255)
    image.paste(portrait, (s(645), s(50)), mask)
    draw.ellipse(box(645, 50, 750, 155), outline="#FFD65A", width=s(3))
    text(395, 50, "ISKCON SARJAPUR BHAKTI CENTRE", 20, maroon, True, "ma", 485)
    text(395, 86, "Book Marathon", 50, "#FFFFFF", True, "ma", 485)
    text(395, 144, "Daily Book Distribution Report", 23, maroon, True, "ma", 485)
    try:
        report_day = date.fromisoformat(str(report["date"]))
        banner_date = f"{report_day:%A} · {report_day.day} {report_day:%B %Y}"
    except ValueError:
        banner_date = str(report["date"])
    rounded((222, 194, 562, 236), maroon, radius=22)
    text(392, 203, banner_date, 20, "#FFE6A5", True, "ma", 320)

    rounded((35, 282, 750, 406), maroon, radius=18)
    text(392, 301, "“Books are the basis, purity is the force, preaching is the essence,", 19, "#FFFFFF", False, "ma", 670)
    text(392, 333, "utility is the principle.”", 19, "#FFFFFF", False, "ma", 670)
    text(700, 369, "— Srila Prabhupada", 18, "#FFE7AD", True, "ra", 640)

    section(430, "TODAY’S DISTRIBUTION")
    rounded((35, 466, 386, 640), "#17639E", radius=16)
    rounded((397, 466, 750, 640), "#08765A", radius=16)
    text(54, 486, "BOOKS TODAY", 19, "#FFFFFF", True)
    text(54, 514, f"{report['daily_total_copies']:,}", 50, "#FFFFFF", True, max_width=310)
    names = [str(row["category"]) for row in rows if row["copies"]]
    lines = []
    for name in names:
        candidate = f"{lines[-1]} · {name}" if lines else name
        if lines and draw.textbbox((0, 0), candidate, font=_font(s(15)))[2] > s(310):
            lines.append(name)
        elif lines:
            lines[-1] = candidate
        else:
            lines.append(name)
    if len(lines) > 3:
        lines = lines[:2] + ["and other categories"]
    for index, line in enumerate(lines or ["No books distributed"]):
        text(54, 573 + index * 19, line, 15, "#FFFFFF", max_width=310)
    text(416, 486, "POINTS TODAY", 19, "#FFFFFF", True)
    text(416, 514, _format_number(report["daily_total_points"]), 50, "#FFFFFF", True, max_width=310)

    section(660, "BOOK-WISE SUMMARY")
    draw.rectangle(box(35, table_top, 279, table_top + 64), fill=maroon)
    draw.rectangle(box(279, table_top, 516, table_top + 64), fill=orange)
    draw.rectangle(box(516, table_top, 750, table_top + 64), fill=purple)
    text(50, table_top + 21, "Category", 19, "#FFFFFF", True)
    for x, first, second in (
        (338, "Today", "Books"), (457, "Today", "Points"),
        (575, "Overall", "Books"), (693, "Overall", "Points"),
    ):
        text(x, table_top + 8, first, 18, "#FFFFFF", True, "ma")
        text(x, table_top + 30, second, 18, "#FFFFFF", True, "ma")
    overall = {row["category"]: row for row in report["overall"]}
    columns = (338, 457, 575, 693)
    for index, row in enumerate(rows):
        top = table_top + 64 + index * row_height
        draw.rectangle(box(35, top, 750, top + row_height), fill="#FFDF96" if index % 2 == 0 else "#FFECB9")
        category = str(row["category"])
        total = overall.get(category, {"copies": 0, "points": 0})
        color = CATEGORY_COLORS.get(category, CATEGORY_COLORS["Other"])
        draw.ellipse(box(50, top + 20, 61, top + 31), fill=color)
        text(69, top + 12, category, 19, ink, True, max_width=200)
        for x, value in zip(columns, (row["copies"], row["points"], total["copies"], total["points"])):
            text(x, top + 12, _format_number(value) if value else "–", 20, ink, True, "ma", 100)
    total_top = table_top + 64 + len(rows) * row_height
    draw.rectangle(box(35, total_top, 750, total_top + row_height), fill=maroon)
    text(50, total_top + 12, "Total", 20, "#FFFFFF", True)
    for x, value in zip(columns, (report["daily_total_copies"], report["daily_total_points"], report["overall_total_copies"], report["overall_total_points"])):
        text(x, total_top + 12, _format_number(value), 20, "#FFFFFF", True, "ma", 100)

    section(progress_top, "MARATHON PROGRESS")
    rounded((35, progress_top + 39, 750, progress_top + 200), "#FFFFFF", radius=16, outline="#F5E9D1")
    achieved = _format_number(report["total_book_points"])
    target = _format_number(report["target_points"])
    text(55, progress_top + 55, f"{achieved} / {target}", 30, maroon, True, max_width=430)
    percent = report["target_progress_pct"]
    text(725, progress_top + 57, f"{percent:.2f}%" if percent is not None else "N/A", 29, orange, True, "ra", 205)
    text(55, progress_top + 97, "Total Book Points / Target Points", 17, ink, max_width=620)
    rounded((55, progress_top + 128, 730, progress_top + 143), "#FFE6A3", radius=7)
    if percent is not None and percent > 0:
        right = 55 + 675 * min(percent, 100) / 100
        rounded((55, progress_top + 128, max(62, right), progress_top + 143), "#FB9B02", radius=7)
    target_text = f"Target: {target} points" if percent is not None else "Set a target in Settings"
    text(725, progress_top + 156, target_text, 16, maroon, True, "ra", 660)
    period = f"Report period: {report['period_start_date'] or 'all time'} through {report['period_end_date'] or report['date']}"
    text(35, progress_top + 211, period, 13, "#745A55", max_width=715)

    section(donation_top, "SHASTRA DAAN")
    rounded((35, donation_top + 38, 386, donation_top + 150), "#FFFFFF", radius=14, outline="#E9B945", width=2)
    rounded((397, donation_top + 38, 750, donation_top + 150), "#FFFFFF", radius=14, outline="#BB6B88", width=2)
    text(52, donation_top + 50, "Shastra Daan Collected", 19, maroon, True, max_width=315)
    text(414, donation_top + 50, "Shastra Daan Books Distributed", 18, maroon, True, max_width=315)
    text(414, donation_top + 91, "N/A", 29, maroon, True)
    text(414, donation_top + 126, "Not tracked by this app", 12, "#745A55", max_width=300)
    with Image.open(_RUPEE_SYMBOL) as source:
        rupee_symbol = source.convert("RGBA")
    _draw_currency_cell(image, draw, box(52, donation_top + 82, 365, donation_top + 139), report["shastra_daan_collected"], "#FFFFFF", _font(s(28), True), rupee_symbol)
    text(52, donation_top + 169, "Total Lakshmi Collected", 18, maroon, True)
    _draw_currency_cell(image, draw, box(370, donation_top + 162, 725, donation_top + 217), report["total_lakshmi_collected"], "#FFF6E7", _font(s(24), True), rupee_symbol)

    draw.rectangle(box(0, footer_top, 785, height), fill=maroon)
    text(392, footer_top + 14, "Hare Krishna! Thank you for your seva", 23, "#FFFFFF", True, "ma", 730)
    text(392, footer_top + 49, "ISKCON Whitefield · Bhakti Centre, Sarjapur", 17, "#FFE7AD", False, "ma", 730)

    output = BytesIO()
    image.save(output, format="JPEG", quality=94, optimize=True)
    return output.getvalue()
