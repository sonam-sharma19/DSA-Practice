"""
Problem 10: Left Rotate an Array by D Place
 
Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:

~Brute force
Find the effective rotation using d = d % n.
Store the first d elements in a temporary array.
Shift the remaining elements to the left by d positions.
Copy the temporary elements to the end of the array.
Return the rotated array.

~optimal approach
Find the effective rotation using d = d % n.
Reverse the first d elements.
Reverse the remaining n - d elements.
Reverse the entire array.
Return the rotated array.

Time Complexcity : O(n)
Space Complexcity : O(1)

"""
def reverse(arr, start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1


def left_rotate(arr, d):
    n = len(arr)
    d = d % n

    reverse(arr, 0, d - 1)
    reverse(arr, d, n - 1)
    reverse(arr, 0, n - 1)

    return arr

#Example test
arr = [1,2,3,4,5,6,7]
print(left_rotate(arr, 2))