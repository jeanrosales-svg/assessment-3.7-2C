def build_unique_letter_array(full_name: str) -> list[str]:
    """Extract unique alphabetic characters from full_name, excluding symbols/spaces."""
    seen = set()
    unsorted_array = []

    for char in full_name.upper():
        # Exclude spaces, numbers, or symbols; discard duplicate letters
        if char.isalpha() and char not in seen:
            seen.add(char)
            unsorted_array.append(char)

    return unsorted_array


def bubble_sort_letters(arr: list[str]) -> list[str]:
    """Return a new list sorted in ascending alphabetical order using Bubble Sort."""
    sorted_array = arr.copy()
    n = len(sorted_array)

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if sorted_array[j] > sorted_array[j + 1]:
                sorted_array[j], sorted_array[j + 1] = sorted_array[j + 1], sorted_array[j]
                swapped = True
        if not swapped:
            break

    return sorted_array


def main():
    full_name = "JEAN ROSALES"

    # Guard against accidental symbols if editing full_name later
    unsorted_letters = build_unique_letter_array(full_name)
    sorted_letters = bubble_sort_letters(unsorted_letters)

    print("Full Name:", full_name)
    print("Unsorted Array (unique letters):", unsorted_letters)
    print("Sorted Array (Bubble Sort):   ", sorted_letters)


if __name__ == "__main__":
    main()