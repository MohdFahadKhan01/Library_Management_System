def print_books(books):
    i = 1
    for items in books:
        print(f"{i}. {items}")
        i += 1


def get_book_data_from_file(file):
    with open(file) as f:
        books_data = f.read()
        books_data = books_data.strip()

        if not books_data:
            return []

        books_data = books_data.split("\n")
        return books_data


def save_book_data(book_text, book_list):
    with open(book_text, "w") as f:
        for items in book_list:
            f.write(items + "\n")


def issue_books():
    available_books = get_book_data_from_file("available_books.txt")
    print("\nBooks Available")
    print_books(available_books)

    issued_books = get_book_data_from_file("issued_books.txt")

    choice = "y"
    while choice != "n" and len(available_books) != 0:
        index = int(input("Enter the Index of book you want to issue: "))
        print(f"{available_books[index - 1]} book issued\n")

        issued_books.append(available_books[index - 1])
        available_books.pop(index - 1)
        print("Available books now")
        print_books(available_books)

        choice = input("Do you want to issue another book (Input n to exit): ").lower()

    print("\nIssued Books")
    print_books(issued_books)

    save_book_data("issued_books.txt", issued_books)
    save_book_data("available_books.txt", available_books)


def return_books():
    available_books = get_book_data_from_file("available_books.txt")
    issued_books = get_book_data_from_file("issued_books.txt")

    choice = "y"

    while choice != "n" and len(issued_books) != 0:
        print("Books Left to return")
        print_books(issued_books)

        index = int(input("Enter the index of book you want to return: "))
        print(f"{issued_books[index - 1]} book returned\n")
        available_books.append(issued_books[index - 1])
        issued_books.pop(index - 1)

        if len(issued_books) == 0:
            break

        choice = input("Do you want to return another book (Input n to exit): ").lower()

    save_book_data("issued_books.txt", issued_books)
    save_book_data("available_books.txt", available_books)


def main():
    choice = int(
        input("Want to issue or return the book\n1. Issue\n2. Return\nPress 1 or 2\n: ")
    )

    if choice == 1:
        issue_books()
    else:
        return_books()


if __name__ == "__main__":
    main()
