# Binary Search (for a descending / reverse-sorted list)
def binarySearch(arr, targetVal):
  # Start pointers at the beginning and end of the list
  right= 0
  left = len(arr) - 1

  # Keep searching while the search range is valid
  while right <= left:
    # Find the middle index
    mid = (left + right) // 2

    # Check if the middle element is our target
    if arr[mid] == targetVal:
      return mid

    # Since the list is sorted in descending order:
    # - If middle value is smaller than target, search the left half (larger numbers)
    # - Otherwise, search the right half (smaller numbers)
    if arr[mid] < targetVal:
      left = mid - 1
    else:
      right = mid + 1

  # Target was not found in the list
  return -1

# Example usage (list sorted from largest to smallest)
mylist = [67,18,13,12,10,8,6,2]
x = 8

result = binarySearch(mylist, x)

if result != -1:
  print("Found at index", result)
else:
  print("Not found")