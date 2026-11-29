# Linear Search: checks each element one by one until the target is found
def linearSearch(arr, targetVal):
  # Loop through every index in the list
  for i in range(len(arr)):
    # If the current element matches the target, return its index
    if arr[i] == targetVal:
      return i
  # Return -1 if the target is not in the list
  return -1

# Example usage
mylist = [3, 7, 2, 9, 5, 1, 8, 4, 6]
x = 99

result = linearSearch(mylist, x)

if result != -1:
  print("Found at index", result)
else:
  print("Not found")
