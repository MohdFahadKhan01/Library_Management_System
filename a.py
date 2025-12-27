# with open("a.json") as f:
#     file_data = f.read()
#     print(len(file_data), "  $$$  ", type(file_data))


print(int(7))

try:
    with open("issued_books.json") as f:
        data = f.read()

except FileNotFoundError:
    print("File not Found ")
    a = input("Enter a new file name:")

    with open(a) as f:
        data = f.read()
        print(data)
