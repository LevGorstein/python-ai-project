def update_excel_workbook(df: pd.DataFrame) -> None:
    wb = openpyxl.load_workbook(TEMPLATE_XLSX)
    ws = wb["Kommun Tax & Salary Data"]

    # Update subtitle to reflect all 290 municipalities
    ws["A2"] = "All 290 Swedish municipalities: 2026 kommunal + regional tax rates vs. median income (Source: SCB)"

    # Unmerge the bottom footnote (A21:H21) before clearing rows 5..21
    if "A21:H21" in [str(rng) for rng in ws.merged_cells.ranges]:
        ws.unmerge_cells("A21:H21")

    # Capture styles from rows 5 (white) and 6 (zebra tint) and rows 15-21 (summary/footer)
    row5_styles = [copy(ws.cell(5, c)._style) for c in range(1, 9)]
    row6_styles = [copy(ws.cell(6, c)._style) for c in range(1, 9)]
    footer_rows = []
    for r in range(15, 22):
        footer_rows.append([
            (ws.cell(r, c).value, copy(ws.cell(r, c)._style), ws.cell(r, c).number_format)
            for c in range(1, 9)
        ])

    # Clear old rows 5..21
    for r in range(5, ws.max_row + 1):
        for c in range(1, 9):
            ws.cell(r, c).value = None

    # Write all 290 municipalities starting at row 5
    start_row = 5
    for idx, row in df.iterrows():
        r = start_row + idx
        style_src = row5_styles if idx % 2 == 0 else row6_styles
        values = [
            row["Municipality (Kommun)"],
            row["Region"],
            row["2026 Total Tax Rate"],
            int(row["National Tax Rank"]),
            int(row["Median Salary / Mo (SEK)"]),
            f"=E{r}*12",
            int(row["Annual Median Net Income (SEK)"]),
            int(row["Net Income Rank"]),
        ]
        for c, (val, st) in enumerate(zip(values, style_src), start=1):
            cell = ws.cell(r, c, val)
            cell._style = copy(st)

    end_row = start_row + len(df) - 1  # Row 294

    # Re-append summary & benchmark rows below row 294 with updated dynamic formulas
    summary_start = end_row + 1
    for offset, f_row in enumerate(footer_rows):
        r = summary_start + offset
        for c, (val, st, num_fmt) in enumerate(f_row, start=1):
            if offset == 0:  # National 290-Kommun Average row
                if c == 1:
                    val = "All 290 Municipalities Average"
                elif c == 3:
                    val = f"=AVERAGE(C{start_row}:C{end_row})"
                elif c == 5:
                    val = f"=AVERAGE(E{start_row}:E{end_row})"
                elif c == 6:
                    val = f"=AVERAGE(F{start_row}:F{end_row})"
                elif c == 7:
                    val = f"=AVERAGE(G{start_row}:G{end_row})"
            cell = ws.cell(r, c, val)
            cell._style = copy(st)
            if num_fmt:
                cell.number_format = num_fmt

    # Re-merge the footnote row across columns A:H at its new row index (summary_start + 6)
    note_row = summary_start + 6
    ws.merge_cells(f"A{note_row}:H{note_row}")

    wb.save(OUTPUT_XLSX)
    print(f"Saved updated 290-kommun Excel workbook to: {OUTPUT_XLSX}")
