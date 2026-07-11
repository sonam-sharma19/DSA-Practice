"""
Problem 12 : Move all the Zeroes to the end

Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Time Complexity: O(n)
Space Complexity: O(1)
"""
def move_zeros(arr):
   
    j = 0
    for i in range(len(arr)):
        if arr[i] != 0:   
            arr[j] = arr[i]   # place arr[i] at index j
            j+=1   # then increase j
        
    while j < len(arr):
        arr[j] = 0
        j += 1
    return arr
       
arr=[1,2,0,3]
print(move_zeros(arr))