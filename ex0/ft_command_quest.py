import sys


def display_stats() -> None:
    length = len(sys.argv)
    print(f"Program name: {sys.argv[0]}")
    if length == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {length - 1}")
        i = 1
        for argument in sys.argv[1:]:
            print(f"Argument {i}: {argument}")
            i += 1
    print(f"Total arguments: {length}")


if __name__ == "__main__":
    print("=== Command Quest ===")
    display_stats()
