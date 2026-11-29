# Selection Sort: finds the smallest element and moves it to the front in each pass
def SelectionSort(arr):
 n = len(arr)

 # Move the boundary of the unsorted part one step at a time
 for i in range(n):
    # Assume the current position holds the smallest value
    min_idx = i

    # Check the rest of the unsorted list for a smaller value
    for j in range(i+1, n):
        if arr[j] < arr[min_idx]:
            min_idx = j

    # Swap the smallest found element with the element at position i
    arr[i], arr[min_idx] = arr[min_idx], arr[i]

 return arr

# Example usage
mylist = [64, 25, 12, 22, 11]
print("Unsorted list:", mylist)
print("Sorted list:", SelectionSort(mylist))