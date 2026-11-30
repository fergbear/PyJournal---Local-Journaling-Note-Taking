# 📓 PyJournal - Local Note-Taking & Journaling CLI

PyJournal is a simple, lightweight command-line journal and note-taking application built entirely in **Python**. It allows users to write, organize, search, and manage daily reflections offline without relying on complex cloud services or heavy external tools.

---

## ✨ Features

- **Local Data Persistence**: Saves all entries locally in a structured `journal_data.json` file.
- **Entry Management (CRUD)**: Create, view, search, and delete journal entries easily.
- **Categorization & Tagging**: Organize notes into categories (e.g., Academic, Personal) and assign custom tags.
- **Search & Filtering**: Search entries by keywords, specific tags, or categories.
- **Journal Analytics & Stats**: View summary metrics including total entry counts, word totals, average words per entry, and tag frequency breakdowns.
- **Clean Terminal UI**: Uses ANSI color highlights and automatic screen clearing for a smooth terminal experience.

---

## 🛠️ Tech Stack & Requirements

- **Language**: Python 3.x
- **Libraries Used**: Standard Python modules only (`json`, `os`, `datetime`). 
- **Dependencies**: None

---

## 📂 Project Structure
pyjournal/
├── pyjournal.py
├── journal_data.json
├── README.md

---

## 🚀 How to Run

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/fergbear/PyJournal---Local-Journaling-Note-Taking.git
   cd pyjournal
   python3 pyjournal.py
