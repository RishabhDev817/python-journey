# Insertion Sort: builds the sorted list one item at a time (like sorting playing cards)
def insertion_sort(arr):
    # Start from the second element (index 1), assuming index 0 is already sorted
    for i in range(1, len(arr)):
        key = arr[i]  # The current element to insert into the sorted part
        j = i - 1

        # Shift elements in the sorted part that are greater than 'key' to the right
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        # Place 'key' in its correct sorted position
        arr[j + 1] = key

    return arr

# Example usage
mylist = [12, 11, 13, 5, 6]
sorted_list = insertion_sort(mylist)    
print("Sorted array is:", sorted_list)