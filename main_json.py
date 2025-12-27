import json


def print_books(books):
    # print(books)
    i = 0
    for key, values in books.items():
        print(f"{i + 1}.{key}- {values}")
        i += 1


def get_book_data_from_file(file):
    with open(file) as f:
        books_data = json.load(f)

        if not books_data:
            return {}

        return books_data


def save_book_data(book_file, book_list_temp):
    with open(book_file, "w") as f:
        json.dump(book_list_temp, f)


def move_books(current_book: str, from_books: dict[str, int], to_books: dict[str, int]):
    from_books[current_book] -= 1

    # count_of_current_book_in_to_books = to_books.get(current_book)
    # if count_of_current_book_in_to_books is None:

    if current_book not in to_books:
        # issued_books.update({current_book: 1})
        to_books[current_book] = 1
    else:
        # issued_books.update({current_book: (value_of_issued_book) + 1})
        to_books[current_book] += 1


def issue_books():
    available_books = get_book_data_from_file("available_books.json")
    print("\nBooks Available")
    print_books(available_books)

    issued_books = get_book_data_from_file("issued_books.json")

    choice = "y"
    while choice != "n" and sum(available_books.values()) != 0:
        index = int(input("Enter the Index of book you want to issue: "))
        current_book = list(available_books.keys())[index - 1]

        move_books(current_book, available_books, issued_books)

        print(f"{current_book} book issued\n")

        print("Available books now")
        print_books(available_books)

        choice = input("Do you want to issue another book (Input n to exit): ").lower()

    print("\nIssued Books")
    print_books(issued_books)

    save_book_data("issued_books.json", issued_books)
    save_book_data("available_books.json", available_books)


def return_books():
    issued_books = get_book_data_from_file("issued_books.json")
    available_books = get_book_data_from_file("available_books.json")
    print("\nBooks Issued")
    print_books(issued_books)

    choice = "y"
    while choice != "n" and sum(issued_books.values()) != 0:
        index = int(input("Enter the Index of book you want to return: "))
        current_book = list(issued_books.keys())[index - 1]

        move_books(current_book, issued_books, available_books)

        print(f"{current_book} book returned\n")

        print("Issued books now")
        print_books(issued_books)

        choice = input("Do you want to return another book (Input n to exit): ").lower()

    print("\nIssued Books")
    print_books(issued_books)

    save_book_data("issued_books.json", issued_books)
    save_book_data("available_books.json", available_books)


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
