import json

from my_io import input_between_or, input_between


class AvailableBooksManager:
    def __init__(self, filename: str):
        self.filename = filename
        self.__get_data_from_file()

    def __get_data_from_file(self):
        try:
            with open(self.filename) as f:
                books_data = json.load(f)

        except FileNotFoundError:
            print(f"Since no file found, creating {self.filename} with demo data")
            self.__books_data = {"Demo Book 1": 5, "Demo Book 2": 7}
            self.save_data()
            return

        if not books_data:
            print(f"Since no data found in {self.filename}, adding demo data")
            books_data = {"Demo Book 1": 5, "Demo Book 2": 7}

        self.__books_data = books_data

    def _get_dict(self) -> dict:
        return self.__books_data

    def set_dict(self, books_data):
        if type(books_data) is not dict:
            raise ValueError("books_data must be a dict.")

        self.__books_data = books_data

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump(self.__books_data, f, indent=4)

    def print(self):
        i = 0
        print("┌", "─" * 3, "┬", "─" * 20, "┬", "─" * 7, "┐", sep="")
        print("│ # │ Title\r\t\t\t │ Count │")
        print("├─", "─" * 2, "┼", "─" * 20, "┼", "─" * 7, "┤", sep="")
        for key, values in self.__books_data.items():
            print(f"│ {i + 1} │ {key}\r\t\t\t │  {values}\r\t\t\t\t │")
            i += 1
        print("└", "─" * 3, "┴", "─" * 20, "┴", "─" * 7, "┘", sep="")

    def count(self):
        return sum(self.__books_data.values())

    def __getitem__(self, index: int) -> str:
        return list(self.__books_data.keys())[index]

    def __len__(self):
        return len(self.__books_data)


class IssuedBooksManager:
    def __init__(self, filename: str, username: str):
        self.filename = filename
        self.username = username
        self.__get_data_from_file()

    def __get_data_from_file(self):
        try:
            with open(self.filename) as f:
                file_data = f.read()
            if len(file_data) == 0:
                books_data_dict = {}

            else:
                books_data_dict: dict[str, list[str]] = json.loads(file_data)

        except FileNotFoundError:
            print("\n File not found, creating a new empty file........ ")
            with open(self.filename, "w") as f:
                f.write("{}")

        if type(books_data_dict) is not dict:
            books_data_dict = {}

        if self.username not in books_data_dict:
            books_data_dict[self.username] = []
        self.__books_data_dict = books_data_dict

    def _get_issued_books(self) -> list:
        return self.__books_data_dict[self.username]

    def _set_issued_books(self, issued_books: list[str]):
        if type(issued_books) is not list:
            raise ValueError("books_data must be a list.")

        self.__books_data_dict[self.username] = issued_books

    def save_data(self):
        with open(self.filename, "w") as f:
            json.dump(self.__books_data_dict, f, indent=4)

    def print(self):
        i = 0
        print("┌", "─" * 3, "┬", "─" * 20, "┐", sep="")
        print("│ # │ Title\r\t\t\t │")
        print("├─", "─" * 2, "┼", "─" * 20, "┤", sep="")

        for items in self._get_issued_books():
            print(f"│ {i + 1} │ {items}\r\t\t\t │")

            i += 1
        print("└", "─" * 3, "┴", "─" * 20, "┘", sep="")

    def __getitem__(self, index: int) -> str:
        return self._get_issued_books()[index]

    def count(self):
        length = len(self._get_issued_books())
        return length


def move_books_available_to_issued(
    current_book: str,
    available_books: AvailableBooksManager,
    issued_books: IssuedBooksManager,
):
    available_books_data = available_books._get_dict()
    issued_books_data = issued_books._get_issued_books()

    if available_books_data[current_book] <= 0:
        print(f"{current_book} book not available")

    elif current_book not in issued_books_data:
        available_books_data[current_book] -= 1
        issued_books_data.append(current_book)
        print(f"\n[{current_book} book issued]\n")

    else:
        print("\nBook is already issued, you can't issue more than 1 copy !!!!")
        return

    available_books.set_dict(available_books_data)
    issued_books._set_issued_books(issued_books_data)


def move_books_issued_to_available(
    current_book: str,
    issued_books: IssuedBooksManager,
    available_books: AvailableBooksManager,
):
    issued_books_data = issued_books._get_issued_books()
    available_books_data = available_books._get_dict()

    issued_books_data.remove(current_book)
    available_books_data[current_book] += 1

    issued_books._set_issued_books(issued_books_data)
    available_books.set_dict(available_books_data)


def issue_books(
    available_books: AvailableBooksManager, issued_books: IssuedBooksManager
):
    if available_books.count() != 0:
        print("\nBooks Available")
        available_books.print()

        index = input_between_or(
            1,
            len(available_books),
            "n",
            "Enter the Index of book you want to issue (or press n to exit): ",
        )

        while index != "n" and available_books.count() != 0:
            current_book = available_books[index - 1]

            move_books_available_to_issued(current_book, available_books, issued_books)

            print("\nAvailable books now")
            available_books.print()

            if available_books.count() == 0:
                print("No Available Books")
                break

            index = input_between_or(
                1,
                len(available_books),
                "n",
                "Enter the Index to issue another book (or press n to exit): ",
            )

        print("\nIssued Books")
        issued_books.print()

    else:
        print("\nNo Available Books ")


def return_books(
    issued_books: IssuedBooksManager, available_books: AvailableBooksManager
):
    if issued_books.count() != 0:
        print("\nBooks Issued")
        issued_books.print()

        index = input_between_or(
            1,
            issued_books.count(),
            "n",
            "Enter the Index of book you want to return: ",
        )
        while index != "n" and issued_books.count() != 0:
            current_book = issued_books[index - 1]

            move_books_issued_to_available(current_book, issued_books, available_books)

            print(f"\n[{current_book} book returned]\n")

            if issued_books.count() != 0:
                print("\nIssued books now")
                issued_books.print()

            else:
                print("No books left to return")
                break

            index = input_between_or(
                1,
                issued_books.count(),
                "n",
                "Enter the Index to return another book(or press n to exit): ",
            )

        if issued_books.count() != 0:
            print("\nIssued Books")
            issued_books.print()

    else:
        print("No books left to return")


def main():
    username = input("Enter your name: ").lower()

    available_books = AvailableBooksManager("available_books.json")
    issued_books = IssuedBooksManager("issued_books.json", username)

    choice = int(
        input_between(
            1,
            2,
            "Want to issue or return the book\n1. Issue\n2. Return\nPress 1 or 2\n: ",
        )
    )
    if choice == 1:
        issue_books(available_books, issued_books)
    else:
        return_books(issued_books, available_books)

    available_books.save_data()
    issued_books.save_data()


if __name__ == "__main__":
    main()
