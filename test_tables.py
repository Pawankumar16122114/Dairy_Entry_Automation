import docx

def extract_text(filepath):
    doc = docx.Document(filepath)
    text = []
    
    # Check tables
    print(f"Number of tables: {len(doc.tables)}")
    for i, table in enumerate(doc.tables):
        for j, row in enumerate(table.rows):
            for k, cell in enumerate(row.cells):
                cell_text = cell.text.strip()
                if cell_text:
                    text.append(f"--- Table {i} Row {j} Cell {k} ---")
                    text.append(cell_text)
                    
    with open("table_dump.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(text))

extract_text("d:/diary-automation/MindMatrix_Daily_Dairy112.docx")
