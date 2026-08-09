def lengthOfLongestSubstring(s: str) -> int:
    char_index = {}   # char -> last seen index
    left = 0
    max_len = 0
    
    for right in range(len(s)):
        char = s[right]
        
        # If char is seen before AND it's within the current window, shrink window
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1
        
        char_index[char] = right
        max_len = max(max_len, right - left + 1)
    
    return max_len


# Test
print(lengthOfLongestSubstring("abcabcbb"))  # 3
print(lengthOfLongestSubstring("bbbbb"))     # 1
print(lengthOfLongestSubstring("pwwkew"))    # 3
print(lengthOfLongestSubstring(""))          # 0