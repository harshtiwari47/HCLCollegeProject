"""Build the polished project report PDF with current dashboard screenshots."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "pdf" / "Sales_Performance_Project_Report.pdf"
SHOT_OVERVIEW = ROOT / "screenshots" / "website-overview.png"
SHOT_DETAIL = ROOT / "screenshots" / "product-detail.png"
PAGE = landscape(A4)
GREEN = colors.HexColor("#234F43")
GREEN_2 = colors.HexColor("#43816B")
PALE = colors.HexColor("#EEF4EF")
PALE_2 = colors.HexColor("#F6F7F4")
INK = colors.HexColor("#1D2924")
MUTED = colors.HexColor("#6D7971")
LINE = colors.HexColor("#DDE4DE")
ORANGE = colors.HexColor("#D78352")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Eyebrow", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8, leading=11, textColor=GREEN_2, spaceAfter=6, tracking=1.1))
styles.add(ParagraphStyle(name="Hero", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=30, leading=34, textColor=INK, alignment=TA_LEFT, spaceAfter=9))
styles.add(ParagraphStyle(name="Subtitle", parent=styles["Normal"], fontName="Helvetica", fontSize=12, leading=17, textColor=MUTED))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=21, leading=25, textColor=INK, spaceAfter=5))
styles.add(ParagraphStyle(name="SectionSub", parent=styles["Normal"], fontName="Helvetica", fontSize=10, leading=14, textColor=MUTED, spaceAfter=14))
styles.add(ParagraphStyle(name="BodyCopy", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.5, leading=14, textColor=INK, spaceAfter=7))
styles.add(ParagraphStyle(name="SmallCopy", parent=styles["BodyText"], fontName="Helvetica", fontSize=8, leading=11, textColor=MUTED))
styles.add(ParagraphStyle(name="MetricLabel", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8, leading=10, textColor=MUTED, spaceAfter=4))
styles.add(ParagraphStyle(name="MetricValue", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=17, leading=20, textColor=GREEN))
styles.add(ParagraphStyle(name="TableHead", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8, leading=10, textColor=colors.white))
styles.add(ParagraphStyle(name="TableCell", parent=styles["Normal"], fontName="Helvetica", fontSize=8.3, leading=11, textColor=INK))
styles.add(ParagraphStyle(name="Callout", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=11, leading=15, textColor=GREEN))
styles.add(ParagraphStyle(name="ScreenshotTitle", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=19, leading=23, textColor=INK, spaceAfter=4))


def P(text, style="BodyCopy"):
    return Paragraph(text, styles[style])


def metric_card(label, value, note):
    content = [P(label.upper(), "MetricLabel"), P(value, "MetricValue"), P(note, "SmallCopy")]
    return Table([[content]], colWidths=[(PAGE[0] - 76) / 4], rowHeights=[69], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PALE_2), ("BOX", (0, 0), (-1, -1), .6, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 10), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))


def rows_table(rows, widths, header=True):
    data = []
    for ridx, row in enumerate(rows):
        style = "TableHead" if header and ridx == 0 else "TableCell"
        data.append([P(str(cell), style) for cell in row])
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 0), (-1, -1), .45, LINE),
    ]
    if header:
        commands += [("BACKGROUND", (0, 0), (-1, 0), GREEN), ("LINEBELOW", (0, 0), (-1, 0), 0, GREEN)]
    for idx in range(1 if header else 0, len(rows)):
        if idx % 2 == 0:
            commands.append(("BACKGROUND", (0, idx), (-1, idx), PALE_2))
    return Table(data, colWidths=widths, repeatRows=1 if header else 0, style=TableStyle(commands))


def footer(canvas, doc):
    canvas.saveState()
    width, height = PAGE
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(.55)
    canvas.line(38, 27, width - 38, 27)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(38, 15, "HCL Career Shaper - Project 1  |  Sample Superstore")
    canvas.drawRightString(width - 38, 15, f"SALES PERFORMANCE  /  {doc.page:02d}")
    canvas.restoreState()


def screenshot_page(title, subtitle, path, caption):
    flow = [P("WEBSITE SCREENSHOT", "Eyebrow"), P(title, "ScreenshotTitle"), P(subtitle, "SectionSub")]
    img = Image(str(path))
    max_w = PAGE[0] - 76
    max_h = PAGE[1] - 164
    scale = min(max_w / img.imageWidth, max_h / img.imageHeight)
    img.drawWidth = img.imageWidth * scale
    img.drawHeight = img.imageHeight * scale
    frame = Table([[img]], colWidths=[max_w], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white), ("BOX", (0, 0), (-1, -1), .7, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    flow.extend([frame, Spacer(1, 8), P(caption, "SmallCopy")])
    return flow


def build():
    if not SHOT_OVERVIEW.is_file() or not SHOT_DETAIL.is_file():
        raise SystemExit("Website screenshots are missing; capture them before building the report.")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(OUT), pagesize=PAGE, rightMargin=38, leftMargin=38, topMargin=34, bottomMargin=39, title="Sales Performance Project Report", author="HCL Career Shaper Project 1")
    story = []

    # Page 1 - Cover and executive summary.
    story += [Spacer(1, 22), P("HCL CAREER SHAPER  /  PROJECT 01  /  RETAIL & E-COMMERCE", "Eyebrow"),
              P("Sales performance<br/>dashboard", "Hero"),
              P("An interactive view of sales, profit, orders, products, and regions across the Sample Superstore dataset.", "Subtitle"),
              Spacer(1, 22)]
    cards = [[metric_card("Total sales", "$2,297,200.86", "2014-2017"), metric_card("Total profit", "$286,397.02", "12.47% profit margin"), metric_card("Orders", "5,009", "$458.61 average order value"), metric_card("Units sold", "37,873", "9,994 transaction rows")]]
    story += [Table(cards, colWidths=[(PAGE[0] - 76) / 4] * 4, style=TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 8)])), Spacer(1, 24)]
    story += [P("Project overview", "Section"),
              P("This project turns the supplied Superstore transaction workbook into a responsive website for exploring business performance. Interactive filters recalculate the headline KPIs and charts, while product selection reveals product-level sales, profit, and units. The accompanying CSV is a privacy-conscious extract with only the transaction and product fields used by the dashboard.", "BodyCopy"),
              Spacer(1, 9),
              Table([[P("THE MAIN STORY", "Eyebrow"), P("Technology leads category sales at $836,154.03. The West region leads regional sales at $725,457.82. The Canon imageCLASS 2200 Advanced Copier is the top product by sales at $61,599.82.", "Callout")]], colWidths=[130, PAGE[0] - 76 - 130], style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE), ("BOX", (0, 0), (-1, -1), .7, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 13), ("RIGHTPADDING", (0, 0), (-1, -1), 13), ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12)]))]

    # Page 2 - Findings and data checks.
    story += [PageBreak(), P("PROJECT FINDINGS", "Eyebrow"), P("Performance & data quality", "Section"), P("Headline results are calculated from the 9,994 transaction rows in the supplied workbook.", "SectionSub")]
    findings = [
        ["Area", "Result", "Interpretation"],
        ["Category leader", "Technology - $836,154.03 sales; $145,454.95 profit", "Largest sales and profit contribution among the three categories."],
        ["Regional leader", "West - $725,457.82 sales; $108,418.45 profit", "West has the strongest sales and profit total across four regions."],
        ["Best-selling product", "Canon imageCLASS 2200 Advanced Copier - $61,599.82 sales", "The product is a Technology / Copiers item; recorded profit is $25,199.93."],
        ["Peak sales month", "November 2017", "The monthly series covers 48 months from January 2014 through December 2017."],
        ["Loss-making transactions", "1,871 rows have negative profit", "These rows are retained as valid sales; removing them would overstate profitability."],
        ["Loss-making sub-category", "Tables - -$17,725.48 total profit", "Review discounting and product mix before treating this as a volume issue."],
    ]
    story += [rows_table(findings, [116, 258, PAGE[0] - 76 - 374]), Spacer(1, 17), P("Data quality checks", "Section")]
    quality = [
        ["Check", "Result", "Treatment"],
        ["Rows and columns", "9,994 rows; 21 source fields in the quality report", "All source rows are carried into the analysis."],
        ["Missing values / duplicate IDs", "0 missing cells; 0 duplicate Row IDs; 0 exact duplicate rows", "No rows were removed for these conditions."],
        ["Dates and sales", "0 invalid dates; 0 ship dates before orders; 0 negative sales rows", "Order and ship date checks are reported as passed."],
        ["Negative profit", "1,871 rows", "Valid loss-making rows are preserved in totals and charts."],
    ]
    story += [rows_table(quality, [180, 272, PAGE[0] - 76 - 452]), Spacer(1, 8), P("The supplied analysis workbook adds derived columns for year, month, quarter, and shipping days. The website dataset excludes customer names, customer IDs, and postal codes.", "SmallCopy")]

    # Page 3 - Method, website, and source notes.
    story += [PageBreak(), P("SOLUTION DESIGN", "Eyebrow"), P("Method & implementation", "Section"), P("A lightweight local application keeps the dashboard easy to run, inspect, and publish.", "SectionSub")]
    method = [
        ["Layer", "Implementation"],
        ["Data preparation", "Python with openpyxl reads the Cleaned_Data sheet and exports 9,994 rows to JSON and CSV. Customer names, customer IDs, and postal codes are omitted."],
        ["Dashboard interface", "HTML, responsive CSS, and vanilla JavaScript. SVG charts are rendered in the browser without a charting runtime dependency."],
        ["Local server", "Python standard-library HTTP server serves the page and dataset on http://127.0.0.1:8000."],
        ["Analysis logic", "Sales and profit are summed from transaction rows. Orders use distinct Order IDs. Average order value is total sales divided by distinct orders. Profit margin is total profit divided by total sales."],
    ]
    story += [rows_table(method, [140, PAGE[0] - 76 - 140]), Spacer(1, 16), P("Website capabilities", "Section")]
    features = [
        ["Explore", "Filter by year, region, category, and segment. KPIs, trends, category share, region bars, and product leaders respond to the selected rows."],
        ["Drill down", "Select a top product or search the catalogue to inspect filtered product sales, profit, units, and monthly trend."],
        ["Export", "Download the current filtered transaction rows as CSV."],
        ["Run", "Start with python serve.py. Rebuild the packaged dataset with python scripts/prepare_data.py path-to-workbook.xlsx."],
    ]
    story += [rows_table([["Capability", "Description"], *features], [140, PAGE[0] - 76 - 140]), Spacer(1, 12), P("Project status", "Section")]
    story += [P("The supplied project notes report that SQL logic was checked with SQLite and that Oracle execution and cross-tool reconciliation are pending. The website summarizes the supplied workbook directly; it does not claim Oracle validation. The supplied PDF dashboard is a static export, while this website adds interactive filtering and product detail.", "BodyCopy"), P("Source materials: Sales_Analysis_Output.xlsx; Data_Quality_Report.csv.xls (CSV-formatted quality report); supplied project report and dashboard PDFs.", "SmallCopy")]

    # Pages 4-5 - Captured website views.
    story += [PageBreak(), *screenshot_page("Sales overview", "Full-period KPIs, monthly performance, and category mix.", SHOT_OVERVIEW, "Figure 1. Northstar sales overview in the browser, showing the all-years view and the interactive filter controls.")]
    story += [PageBreak(), *screenshot_page("Product spotlight", "Selected-product results update from the filtered transaction rows.", SHOT_DETAIL, "Figure 2. Product detail for the Canon imageCLASS 2200 Advanced Copier: $61,599.82 sales, $25,199.93 profit, and 20 units.")]

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"Created {OUT}")


if __name__ == "__main__":
    build()
