"""
Problem 7: Removing Duplicates Element in an Array

Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
1. Iterate through the array.
2. Check each element if same then remove

"""
def remove_duplicate(arr):
    if len(arr) == 0:
        return 0
    
    j = 0
    for i in range(1, len(arr) - 1):
        if arr[i] != arr[j]:
            j += 1
            arr[j] = arr[i]

    return arr[:j +1]

#Example Test
arr = [1,1,2,2,3,4,4]
print("Unique element is",remove_duplicate(arr))