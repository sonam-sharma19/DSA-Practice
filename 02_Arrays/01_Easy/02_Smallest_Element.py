"""
Problem 2: Smallest Element in an Array

Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
1. Iterate through the array.
2. Keep track of the minimum element.

Time Complexity: O(n)
Space Complexity: O(1)
"""
def smallest_element(arr):
    smallest = arr[0]
    for num in arr:
        if num < smallest:
            smallest = num
    return smallest

#example test
arr = [3,5,7,1,6]
print("samllest element :" , smallest_element(arr))

