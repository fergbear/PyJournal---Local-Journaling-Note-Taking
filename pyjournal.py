import json
import os
from datetime import datetime

# JSON data storage
DATA_FILE = "journal_data.json"

# Theming
COLOR = {
    "header": "\033[1;36m",   #  cyan
    "accent": "\033[1;35m",   # magenta
    "green": "\033[1;32m",    # green
    "yellow": "\033[1;33m",   # yellow
    "red": "\033[1;31m",      # red
    "text": "\033[0m",        
    "reset": "\033[0m"
}

# clear terminal screen
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# title header
def print_header(title_text):
    print(COLOR["header"] + "=" * 40 + COLOR["reset"])
    print(COLOR["accent"] + "  " + title_text.upper() + COLOR["reset"])
    print(COLOR["header"] + "=" * 40 + COLOR["reset"])

# load notes from json
def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        f = open(DATA_FILE, "r")
        notes = json.load(f)
        f.close()
        return notes
    except:
        return []

# save notes listto json
def save_notes(notes):
    f = open(DATA_FILE, "w")
    json.dump(notes, f, indent=4)
    f.close()

# ad new  entry
def add_note(notes):
    clear_screen()
    print_header("Add New Journal Entry")
    
    title = input(COLOR["text"] + "Enter Title: " + COLOR["reset"])
    content = input(COLOR["text"] + "Enter Content: " + COLOR["reset"])
    category = input(COLOR["text"] + "Enter Category (e.g. Academic, Personal): " + COLOR["reset"])
    tags_input = input(COLOR["text"] + "Enter Tags (comma separated): " + COLOR["reset"])

    # split tags string into list
    tags = []
    for t in tags_input.split(","):
        if t.strip() != "":
            tags.append(t.strip().lower())

    # get current date time
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    # make new note
    new_entry = {
        "id": len(notes) + 1,
        "title": title,
        "content": content,
        "category": category if category != "" else "General",
        "tags": tags,
        "date": now_str
    }

    notes.append(new_entry)
    save_notes(notes)
    print(COLOR["green"] + "\n[Success] Journal entry saved successfully!" + COLOR["reset"])

# view allnotes
def view_notes(notes, is_sub_screen=False):
    if not is_sub_screen:
        clear_screen()
        print_header("All Journal Entries")

    if len(notes) == 0:
        print(COLOR["yellow"] + "No notes found in your journal." + COLOR["reset"])
        return

    for n in notes:
        print(COLOR["header"] + "-" * 40 + COLOR["reset"])
        print(COLOR["accent"] + f"ID #{n['id']} | Title: {n['title']}" + COLOR["reset"])
        print(COLOR["text"] + f"Date: {n['date']} | Category: {n['category']}" + COLOR["reset"])
        tags_str = ", ".join(n["tags"]) if len(n["tags"]) > 0 else "None"
        print(COLOR["yellow"] + f"Tags: #{tags_str}" + COLOR["reset"])
        print(COLOR["text"] + f"Content:\n{n['content']}" + COLOR["reset"])
    print(COLOR["header"] + "-" * 40 + COLOR["reset"])

# search notes by keyword, tag or category
def search_notes(notes):
    clear_screen()
    print_header("Search Entries")
    print(COLOR["text"] + "1. Search by Keyword" + COLOR["reset"])
    print(COLOR["text"] + "2. Search by Tag" + COLOR["reset"])
    print(COLOR["text"] + "3. Search by Category" + COLOR["reset"])

    choice = input(COLOR["accent"] + "\nChoose option (1-3): " + COLOR["reset"])
    results = []

    if choice == "1":
        kw = input(COLOR["text"] + "Enter keyword: " + COLOR["reset"]).lower()
        for n in notes:
            if kw in n["title"].lower() or kw in n["content"].lower():
                results.append(n)
    elif choice == "2":
        tg = input(COLOR["text"] + "Enter tag: " + COLOR["reset"]).lower().strip()
        for n in notes:
            if tg in n["tags"]:
                results.append(n)
    elif choice == "3":
        cat = input(COLOR["text"] + "Enter category: " + COLOR["reset"]).lower().strip()
        for n in notes:
            if cat in n["category"].lower():
                results.append(n)
    else:
        print(COLOR["red"] + "Invalid search option!" + COLOR["reset"])
        return

    clear_screen()
    print_header("Search Results")
    print(COLOR["green"] + f"Found {len(results)} matching entry(ies):\n" + COLOR["reset"])
    view_notes(results, is_sub_screen=True)

# journal statistics and word counts
def show_analytics(notes):
    clear_screen()
    print_header("Journal Analytics & Stats")
    
    if len(notes) == 0:
        print(COLOR["yellow"] + "No notes to analyze yet. Add some entries first!" + COLOR["reset"])
        return

    total_entries = len(notes)
    total_words = 0
    category_count = {}
    tag_count = {}

    for n in notes:
        # count total words in note body
        words = n["content"].split()
        total_words = total_words + len(words)

        # count entry category
        cat = n["category"]
        if cat in category_count:
            category_count[cat] = category_count[cat] + 1
        else:
            category_count[cat] = 1

        # count entry tags
        for t in n["tags"]:
            if t in tag_count:
                tag_count[t] = tag_count[t] + 1
            else:
                tag_count[t] = 1

    avg_words = total_words / total_entries if total_entries > 0 else 0

    print(COLOR["accent"] + f"Total Journal Entries: " + COLOR["text"] + f"{total_entries}" + COLOR["reset"])
    print(COLOR["accent"] + f"Total Words Written:   " + COLOR["text"] + f"{total_words}" + COLOR["reset"])
    print(COLOR["accent"] + f"Average Words/Entry:   " + COLOR["text"] + f"{avg_words:.1f}" + COLOR["reset"])

    print(COLOR["yellow"] + "\nEntries per Category:" + COLOR["reset"])
    for c, cnt in category_count.items():
        print(COLOR["text"] + f"  - {c}: {cnt} entry(ies)" + COLOR["reset"])

    print(COLOR["yellow"] + "\nMost Used Tags:" + COLOR["reset"])
    if len(tag_count) == 0:
        print(COLOR["text"] + "  (No tags used yet)" + COLOR["reset"])
    else:
        for t, cnt in tag_count.items():
            print(COLOR["text"] + f"  - #{t}: used {cnt} time(s)" + COLOR["reset"])

# delet entry
def delete_note(notes):
    clear_screen()
    print_header("Delete Entry")
    view_notes(notes, is_sub_screen=True)
    
    if len(notes) == 0:
        return notes

    try:
        del_id = int(input(COLOR["red"] + "\nEnter Entry ID to delete: " + COLOR["reset"]))
    except:
        print(COLOR["red"] + "Invalid ID number." + COLOR["reset"])
        return notes

    new_notes = []
    deleted = False

    for n in notes:
        if n["id"] == del_id:
            deleted = True
        else:
            new_notes.append(n)

    if deleted:
        # update id index numbers
        for i in range(len(new_notes)):
            new_notes[i]["id"] = i + 1
        save_notes(new_notes)
        print(COLOR["green"] + "\n[Deleted] Note removed successfully!" + COLOR["reset"])
        return new_notes
    else:
        print(COLOR["red"] + "\nEntry ID not found." + COLOR["reset"])
        return notes

# main application menu loop
def main():
    notes = load_notes()

    while True:
        clear_screen()
        print_header("PYJOURNAL CLI APP")
        print(COLOR["text"] + "1. Add New Entry" + COLOR["reset"])
        print(COLOR["text"] + "2. View All Entries" + COLOR["reset"])
        print(COLOR["text"] + "3. Search & Filter Entries" + COLOR["reset"])
        print(COLOR["text"] + "4. View Journal Analytics & Stats" + COLOR["reset"])
        print(COLOR["text"] + "5. Delete Entry" + COLOR["reset"])
        print(COLOR["text"] + "6. Exit" + COLOR["reset"])

        choice = input(COLOR["accent"] + "\nSelect option (1-6): " + COLOR["reset"])

        if choice == "1":
            add_note(notes)
            input(COLOR["text"] + "\nPress Enter to return to menu..." + COLOR["reset"])
        elif choice == "2":
            view_notes(notes)
            input(COLOR["text"] + "\nPress Enter to return to menu..." + COLOR["reset"])
        elif choice == "3":
            search_notes(notes)
            input(COLOR["text"] + "\nPress Enter to return to menu..." + COLOR["reset"])
        elif choice == "4":
            show_analytics(notes)
            input(COLOR["text"] + "\nPress Enter to return to menu..." + COLOR["reset"])
        elif choice == "5":
            notes = delete_note(notes)
            input(COLOR["text"] + "\nPress Enter to return to menu..." + COLOR["reset"])
        elif choice == "6":
            clear_screen()
            print(COLOR["green"] + "Bye! Closing PyJournal CLI..." + COLOR["reset"])
            break
        else:
            print(COLOR["red"] + "Invalid option, please choose 1-6!" + COLOR["reset"])
            input(COLOR["text"] + "\nPress Enter to try again..." + COLOR["reset"])

if __name__ == "__main__":
    main()
