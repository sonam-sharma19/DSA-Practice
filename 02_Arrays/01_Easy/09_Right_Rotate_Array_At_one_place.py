"""
Problem 8: Right Rotate an Array by One Place
 
Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
1. Store the Last element in a temporary variable.
2. Shift all remaining elements one position to the right.
3. Place the stored element at the First index.
4. Return the rotated array.

Time Complexcity : 0(n)
Space Complexcity : 0(1)

"""
def Right_rotate(arr):
    n = len(arr)
    temp = arr[n-1]
    for i in range(n-2, -1, -1):
        arr[i + 1] = arr[i]
    arr[0] = temp
    return arr

arr = [1,2,3,4]
print(Right_rotate(arr))