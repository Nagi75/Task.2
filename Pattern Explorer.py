def triangle(rows):
    for i in range(1, rows + 1):
        print("*" * i)

def number_pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def checkerboard(size):
    for i in range(size):
        for j in range(size):
            if (i + j) % 2 == 0:
                print("█", end=" ")
            else:
                print(" ", end=" ")
        print()

# --- Main Menu ---
while True:
    print("\nPattern Explorer")
    print("1. Right-angled Triangle of *")
    print("2. Number Pyramid")
    print("3. Checkerboard (8x8)")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        rows = int(input("Enter number of rows: "))
        triangle(rows)
    elif choice == "2":
        rows = int(input("Enter number of rows: "))
        number_pyramid(rows)
    elif choice == "3":
        size = int(input("Enter board size (default 8): ") or "8")
        checkerboard(size)
    elif choice == "4":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
