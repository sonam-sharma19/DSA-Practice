"""
Problem 13 : find the missing number

Topic: Arrays
Difficulty: Easy
Source: Striver A2Z

Time Complexity: O(n)
Space Complexity: O(1)
"""
def missing_number(arr):
    n = len(arr) +1
    expectes_sum = n*(n+1)//2
    actual_sum = 0
    for num in arr:
        actual_sum += num
    return expectes_sum - actual_sum

#example test
arr=[1,2,3,5]
print(missing_number(arr))