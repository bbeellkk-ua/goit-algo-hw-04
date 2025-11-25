def merge_sort(arr):
    # Base case: if the array has 0 or 1 element, it's already sorted
    if len(arr) <= 1:
        return arr

    # Divide the array into two halves
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # Recursively sort each half
    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)

    # Merge the sorted halves
    return merge(left_half, right_half)


def merge(left, right):
    merged_array = []
    i = 0  # Pointer for left array
    j = 0  # Pointer for right array

    # Compare elements from both arrays and add the smaller one to merged_array
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged_array.append(left[i])
            i += 1
        else:
            merged_array.append(right[j])
            j += 1

    # Add any remaining elements from the left array
    while i < len(left):
        merged_array.append(left[i])
        i += 1

    # Add any remaining elements from the right array
    while j < len(right):
        merged_array.append(right[j])
        j += 1

    return merged_array
