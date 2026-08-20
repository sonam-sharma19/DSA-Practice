def detectCapitalUse(word):
    uppercase = 0

    # Count uppercase letters
    for ch in word:
        if ch.isupper():
            uppercase += 1

    # Valid cases:
    # 1. All uppercase
    # 2. All lowercase
    # 3. Only first letter uppercase

    if (uppercase == len(word) or
        uppercase == 0 or
        (uppercase == 1 and word[0].isupper())):
        return True

    return False


# Test cases
print(detectCapitalUse("USA"))       # True
print(detectCapitalUse("leetcode"))  # True
print(detectCapitalUse("Google"))    # True
print(detectCapitalUse("FlaG"))      # False
