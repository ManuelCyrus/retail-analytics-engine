def merge_sort(arr):
    # Base case: a list with 0 or 1 element is already sorted
    if len(arr) <= 1:
        return arr

    # Split the array into two halves
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Merge the sorted halves
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    # Merge two sorted lists in descending order (for Top-K queries)
    while i < len(left) and j < len(right):
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append remaining elements from left side
    while i < len(left):
        result.append(left[i])
        i += 1

    # Append remaining elements from right side
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


# Optional: insertion sort for experimental comparison
def insertion_sort(arr):
    arr = arr[:]  # create a copy to avoid modifying original data

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        # Shift elements while they are smaller than key
        while j >= 0 and arr[j][1] < key[1]:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr