<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0052FF&height=200&section=header&text=🎓%20VTU%20Diary%20Automation&fontSize=40&animation=fadeIn&fontColor=ffffff&desc=Automate%20Your%20Internship%20Entries%20in%20Seconds&descAlignY=70&descAlign=62" />

  <!-- Animated Typing SVG -->
  <a href="https://github.com/Readme-Workflows/Readme-Icons">
      <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=4000&pause=1000&color=0052FF&center=true&vCenter=true&width=450&lines=Parse+Word+Document+Entries+%F0%9F%93%9D;Selenium+Web+Automation+%F0%9F%A4%96;Bypass+React+State+Blockers+%E2%9A%A1;Auto-Fill+VTU+Students+Portal+%E2%9C%85" alt="Typing SVG" />
  </a>
  <br/>

  <!-- Badges -->
  <p align="center">
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white" alt="Selenium" />
    <img src="https://img.shields.io/badge/Status-Automated-blueviolet?style=for-the-badge&logo=rocket" alt="Status" />
  </p>
</div>

---

<br/>

## 🌟 Overview

**VTU Diary Automation** is a professional-grade Python utility designed to eliminate the tedious manual entry required by the VTU Student Internship portal. It bridges the gap between your offline records (Word .docx) and the online portal by intelligently parsing tables and simulating human-like interaction with modern React web components.

<br/>

## 🚀 Key Features

### 📑 Intelligent Document Parsing
- **Table-First Design:** Unlike simple text scrapers, this tool iterates through Microsoft Word tables natively to preserve context.
- **Non-Greedy Regex Engine:** Uses advanced lookahead patterns (`[^\n]*`) to ensure section headers never swallow your actual work content.
- **Date Normalization:** Automatically converts human-readable dates (e.g., "13th Mar Dairy") into standard ISO `YYYY-MM-DD` formats.

### 🤖 Advanced Web Automation
- **React/Radix Component Support:** Custom logic to interact with Radix UI dropdowns and "React DayPicker" calendar components.
- **Multi-Skill Randomizer:** Automatically selects **3-4 random skills** for every entry from a configurable pool (Kotlin, Android Studio, UI/UX, etc.).
- **Placeholder-Based Targeting:** Uses `placeholder` attributes as a robust fallback to find text fields even when DOM labels are fragmented by React rendering.
- **Smart Skip Logic:** Automatically detects if an entry for a specific date already exists to prevent duplicate submission errors.

<br/>

## 🛠 Prerequisites & Installation

### 1. Requirements
- [Python 3.10+](https://www.python.org/downloads/)
- Google Chrome Browser

### 2. Setup
```bash
# Clone or download this repository, then run:
pip install selenium python-docx webdriver-manager
```

<br/>

## 💻 Configuration & Usage

### 🗂 Preparation
1. Place your Word document (e.g., `MindMatrix_Daily_Dairy112.docx`) in the project folder.
2. **Skill Customization:** Open `vtu_automation.py` and edit the `available_skills` list to match your tech stack.
3. **Internship Name:** Ensure the `INTERNSHIP_NAME` variable matches exactly what appears in your portal's dropdown.

### 🚀 Execution
```bash
python main.py
```

<details>
<summary><b>📖 Detailed Workflow</b></summary>
<br/>

1. **Browser Init:** The script launches a managed Chrome instance.
2. **Manual Login:** You log in to your account (keeping your credentials secure and private).
3. **Navigate:** Go to the `Internship Diary` section in the dashboard.
4. **Trigger:** Return to the terminal and press **`ENTER`**.
5. **Auto-Pilot:** The script will now loop through all entries found in the Word doc, selecting dates, filling text areas, picking random skills, and clicking "Save" for each entry.
</details>

<br/>

## 🛠 Troubleshooting

> [!TIP]
> **Skills not selecting?** Make sure you hit 'Enter' in the terminal *only after* you are on the correct page.
> **Date format error?** The parser expects headers like "13th Mar Diary" or "24th Feb 2026". Check your Word document formatting if dates are skipped.

> [!WARNING]  
> If the VTU portal undergoes a major redesign, some XPath locators in `vtu_automation.py` may need updating. The script currently uses placeholder-based fallbacks to maximize longevity.

<br/>

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0052FF&height=100&section=footer" />
</div>
