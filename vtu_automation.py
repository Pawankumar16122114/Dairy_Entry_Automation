import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from parser import get_diary_entries

INTERNSHIP_NAME = "MindMatrix"

def start_browser():
    options = webdriver.ChromeOptions()
    # options.add_argument("--start-maximized")
    # Using webdriver manager to get the latest driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver

def open_site(driver):
    driver.get("https://vtu.internyet.in/dashboard/student/student-diary")
    print("\n" + "="*60)
    print("ACTION REQUIRED:")
    print("1. Please log in to your account.")
    print("2. Ensure you are on the Internship Diary page:")
    print("   https://vtu.internyet.in/dashboard/student/student-diary")
    print("3. Press ENTER here in the console to start the automation.")
    print("="*60 + "\n")
    input("Press ENTER when ready...")

def fill_form(driver, entry):
    wait = WebDriverWait(driver, 10)
    print(f"\n🚀 Processing entry for {entry['date']}")
    
    try:
        # Step 1: Ensure we are at the beginning page
        driver.get("https://vtu.internyet.in/dashboard/student/student-diary")
        time.sleep(3)
        
        # Select internship
        print("Selecting Internship...")
        try:
            # We must interact with the Radix Custom Dropdown because React ignores native select updates
            internship_trigger = driver.find_elements(By.ID, "internship_id")
            if internship_trigger:
                print("  -> Found Internship Dropdown Button. Attempting native click...")
                try:
                    internship_trigger[0].click()
                except Exception as e:
                    print(f"  -> [WARNING] Native click failed ({e}). Falling back to Javascript click.")
                    driver.execute_script("arguments[0].click();", internship_trigger[0])
                    
                print("  -> Waiting 1.5s for Radix Dropdown animation...")
                time.sleep(1.5)
                
                print(f"  -> Searching for option matching '{INTERNSHIP_NAME}'...")
                # We look for the text anywhere EXCEPT inside the trigger button itself
                mm_xpath = f"//*[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{INTERNSHIP_NAME.lower()}') and not(@id='internship_id')]"
                mm_options = driver.find_elements(By.XPATH, mm_xpath)
                valid_options = [o for o in mm_options if o.tag_name not in ['label', 'style', 'script', 'title', 'head', 'html', 'body']]
                
                if valid_options:
                    print(f"  -> Found {len(valid_options)} matching option(s). Attempting to click...")
                    try:
                        # Try absolute native click
                        valid_options[-1].click()
                        print("  -> Option click successful!")
                    except Exception as e:
                        print(f"  -> [WARNING] Option native click failed ({e}). Falling back to ActionChains...")
                        try:
                            from selenium.webdriver.common.action_chains import ActionChains
                            ActionChains(driver).move_to_element(valid_options[-1]).click().perform()
                            print("  -> ActionChains click successful!")
                        except Exception as e2:
                            print(f"  -> [WARNING] ActionChains failed ({e2}). Falling back to JS click...")
                            driver.execute_script("arguments[0].click();", valid_options[-1])
                else:
                    print(f"  [-] ALERT: Dropdown opened but option '{INTERNSHIP_NAME}' was NOT found in DOM!")
                time.sleep(1)
        except Exception as e:
            print(f"[-] Could not automate Internship Selection: {e}")

        # Fill date
        print(f"Entering Date: {entry['date']} ...")
        # DUMP HTML FOR DEBUGGING
        try:
            with open("vtu_page.html", "w", encoding="utf-8") as f:
                f.write(driver.page_source)
        except:
            pass

        try:
            date_inputs = driver.find_elements(By.XPATH, "//input[contains(@placeholder, 'Date') or contains(@class, 'date') or @type='date'] | //input[contains(@placeholder, 'Pick a Date')] | //*[contains(text(), 'Pick a Date')]")
            if date_inputs:
                # exclude labels
                valid_inputs = [e for e in date_inputs if e.tag_name != 'label']
                if valid_inputs:
                    date_input = valid_inputs[-1] # Usually the actual element is deeper or we grab the last
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", date_input)
                    time.sleep(0.5)
                    
                    date_input.click()
                    time.sleep(1)
                    
                    # Assuming clicking it opens the calendar popover
                    parts = entry['date'].split('-') # YYYY-MM-DD
                    dd, mm, yyyy = int(parts[2]), int(parts[1]), int(parts[0])
                    
                    # 1. Select the exact year in the react dropdown
                    year_select_elem = driver.find_elements(By.XPATH, "//select[@aria-label='Choose the Year']")
                    if year_select_elem:
                        from selenium.webdriver.support.ui import Select
                        try:
                            Select(year_select_elem[0]).select_by_value(str(yyyy))
                        except Exception as e:
                            print(f"[-] Warning: Failed to select year {yyyy}: {e}")
                    time.sleep(0.5)
                    
                    # 2. Select the exact month (0-indexed in option value)
                    month_select_elem = driver.find_elements(By.XPATH, "//select[@aria-label='Choose the Month']")
                    if month_select_elem:
                        try:
                            Select(month_select_elem[0]).select_by_value(str(mm - 1))
                        except Exception as e:
                            print(f"[-] Warning: Failed to select month {mm}: {e}")
                    time.sleep(0.5)
                    
                    # 3. Click the exact day button (data-day format: M/D/YYYY without leading zeros)
                    target_day_str = f"{mm}/{dd}/{yyyy}"
                    day_btn = driver.find_elements(By.XPATH, f"//button[@data-day='{target_day_str}']")
                    if day_btn:
                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", day_btn[0])
                        time.sleep(0.5)
                        try:
                            day_btn[0].click()
                        except:
                            driver.execute_script("arguments[0].click();", day_btn[0])
                    else:
                        print(f"[-] Could not find the exact day button for {target_day_str} in the calendar popup! (DOM structure might have changed)")
                    
                    time.sleep(1)
                
                # Check for error
                page_src = driver.page_source.lower()
                if "already exists" in page_src or "already entered" in page_src or "already submitted" in page_src:
                    print(f"[*] Skipping {entry['date']} - Already submitted according to page message.")
                    return
                
                print("Clicking Continue...")
                cont_btn = None
                btns = driver.find_elements(By.XPATH, "//button")
                for btn in btns:
                    text = btn.text.lower()
                    if 'continue' in text or 'submit' in text:
                        cont_btn = btn
                        break
                        
                if cont_btn:
                    with open("debug_continue_btn.html", "w", encoding="utf-8") as f:
                        f.write(cont_btn.get_attribute("outerHTML") or "No outerHTML")
                        
                    is_enabled = False
                    for _ in range(5):
                        if cont_btn.is_enabled() and cont_btn.get_attribute("disabled") is None:
                            is_enabled = True
                            break
                        time.sleep(1)
                    
                    if not is_enabled:
                         print("[-] Continue button remained DISABLED. Date format was likely rejected.")
                         return
                        
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", cont_btn)
                    time.sleep(1)
                    
                    try:
                        cont_btn.click()
                    except:
                        driver.execute_script("arguments[0].click();", cont_btn)
                        
                    time.sleep(3)
                else:
                    print("[-] No 'Continue' button found.")
                    return
                
        except Exception as e:
            print(f"[-] Failed setting date... {e}")
            time.sleep(3)

        # Step 2: Fill the main textareas
        print("Filling Diary Textareas...")
        fields = [
            ("ork", entry['work']),
            ("eference", entry['links']),
            ("earning", entry['learnings']),
            ("our", entry['hours']),
            ("locker", entry['blockers']),
            ("kill", entry['skills'])
        ]
        
        form_filled = False
        for search_term, val in fields:
            try:
                if "kill" in search_term:
                    print("  -> Handling Skills Multi-Select Dropdown...")
                    skill_input = None
                    # Search robustly for the visible input text box hidden inside the React-Select wrapper
                    for xpath in [
                        "//label[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'skills')]/parent::*//input[not(@type='hidden')]",
                        "//label[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'skills')]/following-sibling::*//input[not(@type='hidden')]",
                        "//input[contains(@id, 'react-select')]"
                    ]:
                        els = driver.find_elements(By.XPATH, xpath)
                        visible_els = [e for e in els if e.is_displayed()]
                        if visible_els:
                            skill_input = visible_els[-1] # Grabbing the last visible input usually guarantees the text entry box
                            break
                    
                    if skill_input:
                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", skill_input)
                        time.sleep(0.5)
                        import random
                        available_skills = ["Kotlin", "Android Studio", "UI/UX", "Database design", "Data modeling", "Cloud access control", "Flutter", "Git"]
                        chosen_skills = random.sample(available_skills, k=random.randint(3, 4))
                        print(f"  -> Selecting exactly {len(chosen_skills)} random skills: {chosen_skills}")
                        for sk in chosen_skills:
                            try:
                                skill_input.send_keys(sk)
                                time.sleep(0.8) # Wait for dropdown animation to filter options
                                skill_input.send_keys(Keys.ENTER)
                                time.sleep(0.3)
                            except Exception as ex:
                                print(f"  -> [WARNING] Could not type skill {sk}: {ex}")
                        form_filled = True
                    else:
                        print("  -> [-] Could not find the Skills Dropdown input box!")
                    continue

                possible_names = []
                placeholders = []
                
                if "ork" in search_term:
                    possible_names = ["work_summary", "work"]
                    placeholders = ["Briefly describe"]
                elif "eference" in search_term:
                    possible_names = ["reference_links", "links"]
                elif "earning" in search_term:
                    possible_names = ["learnings_outcomes", "learnings"]
                    placeholders = ["What did you learn"]
                elif "our" in search_term:
                    possible_names = ["hours_worked", "hours"]
                    placeholders = ["e.g. 6", "e.g."]
                elif "locker" in search_term:
                    possible_names = ["blockers_risks", "blockers", "risk", "risks"]
                    placeholders = ["There were no major", "No major blockers"]
                
                print(f"  -> Fetching [{search_term.upper()}]. Parsed Word doc text length: {len(val)} chars.")
                if len(val.strip()) == 0:
                    print(f"  -> [WARNING] Word Document parser returned EMPTY text for '{search_term}'. Skipping browser injection.")
                    continue
                
                element = None
                for name in possible_names:
                    els = driver.find_elements(By.NAME, name)
                    if els:
                        element = els[0]
                        break
                        
                if not element:
                    for ph in placeholders:
                        xpath = f"//*[contains(@placeholder, '{ph}')]"
                        els = driver.find_elements(By.XPATH, xpath)
                        if els:
                            element = els[0]
                            break

                if not element:
                    # Upgrade from text() to normalize-space(.) to handle labels that have nested <span> tags for asterisks (*)
                    xpath = f"//label[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{search_term}')]/following-sibling::*//textarea"
                    els = driver.find_elements(By.XPATH, xpath)
                    if not els:
                        xpath = f"//label[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{search_term}')]/parent::*//textarea"
                        els = driver.find_elements(By.XPATH, xpath)
                        if not els:
                            xpath = f"//label[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{search_term}')]/parent::*//input[not(@type='hidden')]"
                            els = driver.find_elements(By.XPATH, xpath)
                            if not els:
                                xpath = f"//label[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '{search_term}')]/following-sibling::input[not(@type='hidden')]"
                                els = driver.find_elements(By.XPATH, xpath)
                                
                    if els:
                        element = els[0]

                if element:
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                    time.sleep(0.2)
                    element.clear()
                    element.send_keys(val)
                    form_filled = True
                    
            except Exception as e:
                print(f"[-] Error filling {search_term}: {e}")
                
        # Automatically Click Save or Submit
        if form_filled:
            print("Submitting the final form...")
            submit_xpaths = [
                "//button[@type='submit']",
                "//button[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'submit')]",
                "//button[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'save')]"
            ]
            
            submitted = False
            for xpath in submit_xpaths:
                buttons = driver.find_elements(By.XPATH, xpath)
                for b in buttons:
                    if b.is_displayed():
                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", b)
                        time.sleep(0.5)
                        try:
                            b.click()
                        except:
                            driver.execute_script("arguments[0].click();", b)
                        submitted = True
                        break
                if submitted:
                     break
                     
            if not submitted:
                print("[-] Submit button not found, please submit manually.")
            else:
                print(f"[+] Successfully Filled & Submitted data for {entry['date']}!")
                
            time.sleep(3)
        else:
            print("[-] Form was not filled. Possibly stuck on Step 1.")
        
    except Exception as e:
        print(f"[-] Failed completely for {entry['date']}: {e}")

if __name__ == "__main__":
    entries = get_diary_entries('MindMatrix_Daily_Dairy112.docx')
    if not entries:
        print("No entries parsed.")
    else:
        driver = start_browser()
        open_site(driver)
        # Process first 3 entries as a test
        for entry in entries:
            fill_form(driver, entry)
            time.sleep(2)
        print("Finished.")