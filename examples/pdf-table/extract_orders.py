import argparse
import json
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

import pdfplumber
from reportlab.lib import colors
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Table, TableStyle


HEADERS = ("Order item", "Qty", "Unit price (USD)")
PAGE_ROWS = (
    (("USB cable", "3", "12.50"), ("Notebook", "2", "8.90")),
    (("Sticker pack", "5", "2.40"),),
)


def write_sample_pdf(path: Path) -> None:
    with path.open("xb") as stream:
        document = Canvas(stream, pagesize=(480, 226), invariant=1)
        document.setTitle("Sample order report")
        for page_number, rows in enumerate(PAGE_ROWS, start=1):
            document.setFont("Helvetica-Bold", 20)
            document.drawString(36, 180, "Sample order report")
            document.setFont("Helvetica", 10)
            document.drawString(36, 160, "Synthetic order data")

            table = Table([HEADERS, *rows], colWidths=(210, 60, 138), rowHeights=22)
            table.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#21475d")),
                        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
                        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#899ba6")),
                    ]
                )
            )
            _, table_height = table.wrapOn(document, 408, 140)
            table.drawOn(document, 36, 140 - table_height)

            document.setFont("Helvetica", 10)
            document.drawRightString(444, 34, f"Page {page_number} of {len(PAGE_ROWS)}")
            document.showPage()
        document.save()


def extract_orders(path: Path) -> dict:
    rows = []
    total = Decimal("0.00")
    with pdfplumber.open(path) as pdf:
        page_count = len(pdf.pages)
        for page_number, page in enumerate(pdf.pages, start=1):
            table = page.extract_table()
            if not table or tuple(table[0]) != HEADERS:
                raise ValueError(f"Expected the order table on page {page_number}")

            for item, quantity_text, price_text in table[1:]:
                quantity = int(quantity_text)
                unit_price = Decimal(price_text)
                subtotal = quantity * unit_price
                total += subtotal
                rows.append(
                    {
                        "page": page_number,
                        "item": item,
                        "quantity": quantity,
                        "unit_price": f"{unit_price:.2f}",
                        "subtotal": f"{subtotal:.2f}",
                    }
                )
    return {"pages": page_count, "rows": rows, "total_usd": f"{total:.2f}"}


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate and extract a sample order PDF.")
    parser.add_argument("--sample-pdf", type=Path, help="Keep the generated PDF at a new path.")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="skill-pdf-") as scratch:
        sample_path = args.sample_pdf or Path(scratch) / "orders.pdf"
        write_sample_pdf(sample_path)
        print(json.dumps(extract_orders(sample_path), indent=2))


if __name__ == "__main__":
    main()
