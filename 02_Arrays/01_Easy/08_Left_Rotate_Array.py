"""
Problem 8: Left Rotate an Array by One Place
 
Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
1. Store the first element in a temporary variable.
2. Shift all remaining elements one position to the left.
3. Place the stored element at the last index.
4. Return the rotated array.

Time Complexcity : 0(n)
Space Complexcity : 0(1)
"""
def Left_rotate(arr):
    temp = arr[0]
    n = len(arr)
    for i in range(1,n):
        arr[i-1] = arr[i]
    arr[n-1] = temp
    return arr

#Example test
arr = [1,2,3,4,5]
print(Left_rotate(arr))
