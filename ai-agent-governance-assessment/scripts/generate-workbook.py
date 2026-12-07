import csv
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

wb = Workbook()
dashboard = wb.active
dashboard.title = "Executive Dashboard"
sources = {
    "Agent Inventory": "registers/agent-inventory.csv",
    "Risk Assessment": "registers/agent-risk-assessment.csv",
    "Control Assessment": "registers/control-assessment.csv",
    "Council Decisions": "registers/council-decision-log.csv"
}
for sheet_name, path in sources.items():
    ws = wb.create_sheet(sheet_name)
    with open(path, newline="") as f:
        for row in csv.reader(f):
            ws.append([int(v) if v.isdigit() else v for v in row])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

risk = wb["Risk Assessment"]
for row in range(2, risk.max_row + 1):
    risk.cell(row, 5, f"=C{row}*D{row}")
    risk.cell(row, 6, f'=IF(E{row}>=6,"High",IF(E{row}>=3,"Medium","Low"))')

dashboard.append(["Ubuntu Assurance Group", "Assessment Summary"])
dashboard.append(["Assessment Scope", "AI Agent Governance"])
dashboard.append(["Total Agents", "=COUNTA('Agent Inventory'!A2:A100)"])
dashboard.append(["High Risk Agents", '=COUNTIF(\'Risk Assessment\'!F2:F100,"High")'])
dashboard.append(["Low Risk Agents", '=COUNTIF(\'Risk Assessment\'!F2:F100,"Low")'])
dashboard.append(["Passed Controls", '=COUNTIF(\'Control Assessment\'!E2:E100,"Pass")'])
dashboard.append(["Pending Controls", '=COUNTIF(\'Control Assessment\'!E2:E100,"Pending")'])
dashboard.append(["Evidence", "Actual Azure tests and simulated agent records"])
dashboard.append(["Limitation", "Individual agent access not verified"])
dashboard.append(["Platform Limitation", "Foundry and Microsoft 365 unavailable"])

for ws in wb.worksheets:
    for cell in ws[1]:
        cell.fill = PatternFill("solid", fgColor="17365D")
        cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            if str(cell.value) in ["High", "On hold", "Pending"]:
                cell.fill = PatternFill("solid", fgColor="FCE4D6")
            elif str(cell.value) in ["Low", "Pass"]:
                cell.fill = PatternFill("solid", fgColor="E2F0D9")
            elif cell.row % 2 == 0:
                cell.fill = PatternFill("solid", fgColor="F2F5F9")
    for col in ws.columns:
        width = max(len(str(c.value or "")) for c in col)
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(width + 3, 16), 48)
    for row in range(2, ws.max_row + 1):
        ws.row_dimensions[row].height = 45
    ws.row_dimensions[1].height = 32

Path("reports").mkdir(exist_ok=True)
output = "reports/AI-Governance-Assessment.xlsx"
wb.save(output)
print(f"Workbook created: {output}")
