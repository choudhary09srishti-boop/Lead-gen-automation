import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter
import os

def export_to_excel(input_file: str):
    """
    Exports cleaned CSV to a professionally formatted Excel file.
    Hot leads are highlighted in red for sales team.
    """

    print(f"📂 Loading: {input_file}")
    df = pd.read_csv(input_file)

    # ── 1. Save to Excel first ────────────────────────────
    os.makedirs("data/exports", exist_ok=True)
    keyword = input_file.split("/")[-1].replace("_cleaned.csv", "")
    output_file = f"data/exports/{keyword}_leads.xlsx"
    df.to_excel(output_file, index=False, sheet_name="Leads")

    # ── 2. Load workbook for formatting ──────────────────
    wb = load_workbook(output_file)
    ws = wb["Leads"]

    # ── 3. Define colors ──────────────────────────────────
    header_fill    = PatternFill("solid", fgColor="2F4F8F")  # Dark blue
    hot_lead_fill  = PatternFill("solid", fgColor="FF4C4C")  # Red
    has_web_fill   = PatternFill("solid", fgColor="C6EFCE")  # Green
    header_font    = Font(bold=True, color="FFFFFF", size=11)
    hot_lead_font  = Font(bold=True, color="FFFFFF")

    # ── 4. Format header row ──────────────────────────────
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    # ── 5. Format data rows ───────────────────────────────
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        lead_status = row[6].value  # Lead Status column
        for cell in row:
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            if lead_status == "🔥 Hot Lead":
                cell.fill = hot_lead_fill
                cell.font = hot_lead_font
            else:
                cell.fill = has_web_fill

    # ── 6. Auto size columns ──────────────────────────────
    for col in ws.columns:
        max_length = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        ws.column_dimensions[col_letter].width = min(max_length + 4, 50)

    # ── 7. Freeze header row ──────────────────────────────
    ws.freeze_panes = "A2"

    # ── 8. Save final Excel ───────────────────────────────
    wb.save(output_file)
    print(f"✅ Excel exported to: {output_file}")
    print(f"🔥 Hot leads highlighted in RED")
    print(f"🌐 Has website highlighted in GREEN")

    return output_file


if __name__ == "__main__":
    export_to_excel("data/cleaned/salons_Indore_cleaned.csv")