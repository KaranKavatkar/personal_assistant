NOTES_FILE = "notes.txt"

def add_note(text):
    if not text:
        return "What should I note down?"
    with open(NOTES_FILE, "a") as f:
        f.write(text + "\n")
    return f"Noted: '{text}'"

def show_notes():
    try:
        with open(NOTES_FILE, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return "You have no notes yet."

    if not lines:
        return "You have no notes yet."

    notes = "\n".join(f"{i+1}. {line.strip()}" for i, line in enumerate(lines))
    return f"Your notes:\n{notes}"