from docx import Document

doc = Document("MindMatrix_Daily_Dairy112.docx")

with open('debug.txt', 'w', encoding='utf-8') as f:
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text = cell.text.strip()
                if text:
                    f.write("========== CELL BEGIN ==========\n")
                    f.write(text)
                    f.write("\n\n")
