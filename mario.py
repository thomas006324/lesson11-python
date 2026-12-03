# Print a right-aligned half-pyramid of height 1 to 8


def main():
    height = get_height()

    # Each row is (height - row) spaces followed by row hashes
    for row in range(1, height + 1):
        print(" " * (height - row) + "#" * row)


def get_height():
    # Keep asking until the input is a whole number from 1 to 8
    while True:
        try:
            height = int(input("Height: "))
            if 1 <= height <= 8:
                return height
        except ValueError:
            # Not a number (e.g. "cat"): int() raises an error, so just ask again
            pass


if __name__ == "__main__":
    main()
