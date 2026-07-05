"""
Problem 6: Second Smallest Element in an Array

Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
1. Iterate through the array.
2. Keep track of the minimum element.

"""
def Second_smallest(arr):

    Second_smallest = float("-inf")
    smallest = arr[0]

    for num in arr:
        if num < smallest :
            Second_smallest = smallest
            smallest = num

        elif num < Second_smallest and num != smallest:
            Second_smallest = num
    
    return Second_smallest

#Example test
arr = [3,2,4,1]
print("Second smallest element:", Second_smallest(arr))