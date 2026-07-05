"""
Problem 1: Largest Element in an Array

Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
1. Iterate through the array.
2. Keep track of the maximum element.

Time Complexity: O(n)
Space Complexity: O(1)
"""

def largest_element(arr):
    largest = arr[0]
    for num in arr:
        if num > largest:
            largest = num
    return largest
        
#Example test 
arr = [3, 8, 1, 10, 5]
print("Largest Element:", largest_element(arr))

#output
#Largest Element: 10
