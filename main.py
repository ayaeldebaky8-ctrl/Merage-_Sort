def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def main():
    print("===== Merge Sort Project =====")

    numbers = list(map(int, input(
        "Enter numbers separated by spaces: "
    ).split()))

    sorted_numbers = merge_sort(numbers)

    print("Original List:", numbers)
    print("Sorted List:", sorted_numbers)


if __name__ == "__main__":
    main()