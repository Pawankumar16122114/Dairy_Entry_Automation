import time
from parser import get_diary_entries
from vtu_automation import start_browser, open_site, fill_form

# 1. Read document and extract entries
entries = get_diary_entries("MindMatrix_Daily_Dairy112.docx")

print(f"Total entries found: {len(entries)}")

if not entries:
    print("No valid diary entries found! Exiting.")
    exit()

# 2. Start browser and prompt user to login
driver = start_browser()
open_site(driver)

# 3. Fill the forms sequentially
for entry in entries:
    fill_form(driver, entry)
    time.sleep(1)
        
print("All finished!")
driver.quit()