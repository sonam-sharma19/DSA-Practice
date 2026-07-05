"""
Problem 3: Checking sorted Element in an Array

Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
1. Iterate through the array.
2. Check each element 

"""
arr = [2,3,4,7,8]

def check_sorted(arr):

    for i in range(len(arr) - 1):
        if arr[i] > arr[i+1]:
            return False
    return True

print(check_sorted(arr))