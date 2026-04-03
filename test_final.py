import parser
entries = parser.get_diary_entries("MindMatrix_Daily_Dairy112.docx")
if entries:
    print(f"Total entries: {len(entries)}")
    print(f"Date: {entries[0]['date']}")
    print(f"Work: {entries[0]['work'][:100]}...")
    print(f"Learnings: {entries[0]['learnings'][:100]}...")
else:
    print("No entries found.")
