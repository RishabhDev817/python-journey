# Bubble Sort: repeatedly compares adjacent elements and swaps them if out of order
def BubbleSort(arr):
    n = len(arr)

    # Outer loop controls the number of passes
    for i in range(n):
        swapped = False  # Track if any swap happens in this pass

        # Inner loop compares adjacent pairs (last i elements are already sorted)
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                # Swap if the left element is greater than the right element
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True

        # If no swaps occurred, the list is already sorted — stop early
        if not swapped:
            break

    return arr

# Example usage
mylist = [64, 34, 25, 12, 22, 11, 90]
print("Unsorted list:", mylist)
print("Sorted list:", BubbleSort(mylist))
