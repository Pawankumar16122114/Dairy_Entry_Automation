import parser
from docx import Document

doc = Document("MindMatrix_Daily_Dairy112.docx")
for i, table in enumerate(doc.tables[:2]): # Just check first 2
    for j, row in enumerate(table.rows[:2]):
        for k, cell in enumerate(row.cells[:2]):
            text = cell.text.strip()
            if not text: continue
            print(f"--- Raw Text (Table {i}) ---")
            print(text[:150] + "...")
            
            work = parser.extract_section(text, r"Work Summary(?: \-.*| \u2013.*)?|What I Worked On.*", r"Reference Links|Learnings|Show Your Work")
            learn = parser.extract_section(text, r"Learnings(?: \/ Outcomes)?", r"Hours Worked")
            
            print(f"> Extracted Work: {work!r}")
            print(f"> Extracted Learn: {learn!r}")
            print()
