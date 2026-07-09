"""
Problem 11: Right Rotate an Array by D Place
 
Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Approach:
~Brute force
Find the effective rotation using d = d % n.
Store the last d elements in a temporary array.
Shift the remaining elements to the right by d positions.
Copy the temporary elements to the beginning of the array.
Return the rotated array.

~optimal approch
Find the effective rotation using d = d % n.
Reverse the first n - d elements.
Reverse the last d elements.
Reverse the entire array.
Return the rotated array.

Time Complexcity : O(n)
Space Complexcity : O(1)
"""

def reverse():
    pass
