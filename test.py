import parser
text = """14th Mar 2026
What I Worked On – Work Summary
Today I continued working...
Hours Worked
7.0 Hours"""
start = r'Work Summary[^\n]*|What I Worked On[^\n]*'
end = r'Hours Worked|Reference|Show|Learn|Block|Skill|$'
print(repr(parser.extract_section(text, start, end)))
