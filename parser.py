import re
from docx import Document
from datetime import datetime

def format_date_for_input(date_str):
    """Converts '2nd FEB DIARY' or '5th Feb Dairy' to 'YYYY-MM-DD'"""
    try:
        # Extract just the date part (e.g. "4th FEB" or "4th March 2026")
        clean_str = re.sub(r'(?i)diary|dairy', '', date_str).strip()
        # Clean string: remove 'nd', 'st', 'rd', 'th'
        clean_str = re.sub(r'(?i)(\d+)(st|nd|rd|th)', r'\1', clean_str).strip()
        
        # Add year if missing
        if len(clean_str.split()) <= 2:
            clean_str += " 2026"
            
        date_obj = datetime.strptime(clean_str, "%d %b %Y")
        return date_obj.strftime("%Y-%m-%d")
    except Exception as e:
        print(f"Date conversion error for '{date_str}': {e}")
        return None

def extract_section(text, start_keyword_regex, end_keyword_regex=None):
    try:
        if end_keyword_regex:
            regex = f"({start_keyword_regex})(.*?)(?=({end_keyword_regex}))"
        else:
            regex = f"({start_keyword_regex})(.*)"
            
        match = re.search(regex, text, re.DOTALL | re.IGNORECASE)
        if match:
            val = match.group(2).strip()
            val = re.sub(r'^[:\-\s]+', '', val)
            return val.strip()
        return ""
    except Exception as e:
        return ""

def get_diary_entries(filepath):
    doc = Document(filepath)
    entries = []
    
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text = cell.text.strip()
                if not text:
                    continue
                
                lines = text.split('\n')
                first_line = lines[0].strip()
                
                date_match = re.search(r'(\d{1,2}(?:st|nd|rd|th)?\s+[A-Za-z]+(?:\s+(?:DIARY|Dairy|diary|dairy|2026))?)', first_line)
                if not date_match:
                    date_match = re.search(r'(\d{1,2}(?:st|nd|rd|th)?\s+[A-Za-z]+(?:\s+(?:DIARY|Dairy|diary|dairy|2026))?)', text)

                if date_match:
                    first_line = date_match.group(1).strip()
                else:
                    continue
                
                formatted_date = format_date_for_input(first_line)
                if not formatted_date:
                    continue
                
                entry = {
                    "date": formatted_date,
                    "work": extract_section(text, r"Work Summary[^\n]*|What I Worked On[^\n]*", r"Hours Worked|Reference Links|Show Your Work|Learnings|Blockers|Skills|$"),
                    "links": extract_section(text, r"Reference Links[^\n]*|Show Your Work[^\n]*", r"Learnings|Hours Worked|Blockers|Skills|$"),
                    "learnings": extract_section(text, r"Learnings[^\n]*", r"Blockers|Hours Worked|Skills|Reference|$"),
                    "hours": extract_section(text, r"Hours Worked[^\n]*", r"Show Your Work|Reference Links|Learnings|Blockers|Skills|$"),
                    "blockers": extract_section(text, r"Blockers[^\n]*", r"Skills(?: Used)?|$"),
                    "skills": extract_section(text, r"Skills[^\n]*", None)
                }
                
                if not entry["work"]: entry["work"] = extract_section(text, r"Work Description", r"Learnings|Skills")
                if not entry["links"]: entry["links"] = extract_section(text, r"Links \& References", r"Skills Applied")

                hours_match = re.search(r'\d+\.?\d*', entry["hours"])
                if hours_match:
                    entry["hours"] = hours_match.group(0)
                else:
                    entry["hours"] = "7.0"

                entries.append(entry)
                
    unique_entries = []
    seen_dates = set()
    for e in entries:
        if e['date'] not in seen_dates:
            seen_dates.add(e['date'])
            unique_entries.append(e)

    return unique_entries

if __name__ == "__main__":
    entries = get_diary_entries("d:/diary-automation/MindMatrix_Daily_Dairy112.docx")
    print(f"Found {len(entries)} valid diary entries:")
    print("-------------------------------------------------")
    for e in entries:
        print(f"[{e['date']}] Hours: {e['hours']}")
        print(f"Work summary preview: {e['work'][:50]}...")
        print("---")