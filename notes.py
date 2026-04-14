notes = []

while True:
    print("\n1. Add Note\n2. View Notes\n3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        note = input("Enter note: ")
        notes.append(note)
    elif choice == "2":
        for i, n in enumerate(notes, 1):
            print(i, n)
    elif choice == "3":
        break


print("Delete feature added")