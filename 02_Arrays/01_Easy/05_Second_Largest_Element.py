"""
Problem 5: Second Largest Element in an Array

Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
1. Iterate through the array.
2. Keep track of the maximum element.

"""
# def second_largest(arr):
#     largest = arr[0]
#     second_largest = arr[0]
#     for num in arr:
#         if num > largest:
#             largest = num
#             second_largest = largest
#     return largest , second_largest

# arr = [3,4,2,1]
# print("second_largest:",second_largest(arr))

def second_largest(arr):

    second_largest = float("-inf")
    largest = arr[0]

    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num

        elif num > second_largest and num != largest:
            second_largest = num

    return second_largest

arr = [2,3,3,4,5]
print("Second largest element is:",second_largest(arr))