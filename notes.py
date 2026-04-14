FILE = "notes.txt"

def load_notes():
    try:
        with open(FILE, "r") as f:
            return f.readlines()
    except:
        return []

def save_notes(notes):
    with open(FILE, "w") as f:
        f.writelines(notes)

notes = load_notes()

while True:
    print("\n1.Add 2.View 3.Delete 4.Exit")
    c = input("Choice: ")

    if c == "1":
        note = input("Note: ") + "\n"
        notes.append(note)
        save_notes(notes)
    elif c == "2":
        for i,n in enumerate(notes,1):
            print(i,n.strip())
    elif c == "3":
        i = int(input("Delete index: "))
        if 0 < i <= len(notes):
            notes.pop(i-1)
            save_notes(notes)
    elif c == "4":
        break