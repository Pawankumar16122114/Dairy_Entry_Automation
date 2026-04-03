import re
from docx import Document
import sys

def parse_docx(filepath):
    doc = Document(filepath)
    full_text = "\n".join([p.text for p in doc.paragraphs])
    
    # Split by date headers
    # "4th FEB DIARY" or "5th Feb Dairy"
    pattern = r'(\d{1,2}(?:st|nd|rd|th)?\s+[A-Za-z]+\s+(?:DIARY|Dairy|diary|dairy))'
    parts = re.split(pattern, full_text)
    
    print(f"Split into {len(parts)} parts")
    
    entries = []
    # parts[0] is everything before the first date (might be empty)
    # parts[1] is the first date
    # parts[2] is the content of the first date
    for i in range(1, len(parts), 2):
        date_str = parts[i].strip()
        content = parts[i+1] if i+1 < len(parts) else ""
        
        def extract_section(start_keyword, end_keyword=None):
            if end_keyword:
                regex = f"{start_keyword}(.*?){end_keyword}"
            else:
                regex = f"{start_keyword}(.*)"
            match = re.search(regex, content, re.DOTALL | re.IGNORECASE)
            if match:
                val = match.group(1).strip()
                # remove any trailing or leading colons or newlines
                val = re.sub(r'^[:\s]+|[:\s]+$', '', val)
                return val
            return ""
        
        entry = {
            "date": date_str,
            "work": extract_section("Work Summary", "Reference Links"),
            "links": extract_section("Reference Links\s*\(optional\)", "Learnings \/ Outcomes"),
            "learnings": extract_section("Learnings \/ Outcomes", "Hours Worked"),
            "hours": extract_section("Hours Worked", "Blockers \/ Risks"),
            "blockers": extract_section("Blockers \/ Risks", "Skills Used"),
            "skills": extract_section("Skills Used", None)
        }
        
        # fallback for missing "(optional)" or different spellings
        if not entry["work"]: entry["work"] = extract_section("Work Summary", "Reference Links")
        if not entry["links"]: entry["links"] = extract_section("Reference Links", "Learnings")
        if not entry["learnings"]: entry["learnings"] = extract_section("Learnings", "Hours Worked")
        if not entry["hours"]: entry["hours"] = extract_section("Hours Worked", "Blockers")
        if not entry["blockers"]: entry["blockers"] = extract_section("Blockers", "Skills")
        
        entries.append(entry)
        
    for e in entries:
        print(f"Date: {e['date']}")
        print(f"Hours: {e['hours']}")
        print("---")
        
if __name__ == "__main__":
    parse_docx("d:/diary-automation/MindMatrix_Daily_Dairy112.docx")
