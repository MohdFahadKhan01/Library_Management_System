def input_between(a: int, b: int, msg: str = ""):
    try:
        inp = int(input(msg))

        while not (a <= inp <= b):
            inp = int(input(f"Enter between [{a} and {b}] : "))

        return inp

    except ValueError:
        print("Invalid Input")
        return input_between(a, b, msg)


def input_between_or(a: int, b: int, or_: str, msg: str = ""):
    inp = input(msg)
    if inp == or_:
        return inp

    try:
        while not (a <= int(inp) <= b):
            inp = input(f"Enter between [{a} and {b}] (or press n to exit) : ")
            inp = int(inp)
        return int(inp)

    except ValueError:
        if inp == or_:
            return inp

        return input_between_or(a, b, or_, msg)


def input_between_or_new(a: int, b: int, or_: str, msg: str = ""):
    while True:
        inp = input(msg)
        if inp == or_:
            return inp

        try:
            inp = int(inp)
            if a <= inp <= b:
                return inp

        except ValueError:
            pass

        print(f"Enter between [{a} and {b}] (or press n to exit): ", end="")


def input_between_or_new2(a: int, b: int, or_: str, msg: str = ""):
    while True:
        inp = input(msg)
        if inp == or_:
            return inp

        if inp.isdigit() and a <= int(inp) <= b:
            return int(inp)

        print(f"Enter between [{a} and {b}] (or press n to exit): ", end="")
