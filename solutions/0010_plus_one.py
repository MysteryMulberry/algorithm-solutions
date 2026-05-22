# LeetCode 10: Plus One
# Difficulty: Easy
# https://leetcode.com/problems/plus-one/

"""
Plus One - Problem Description

Given the problem constraints, implement an efficient solution.

Time Complexity: O(n)
Space Complexity: O(n)
"""

def plus_one(digits):
    n = len(digits)
    for i in range(n - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits

# Test
assert plus_one([1,2,3]) == [1,2,4]
assert plus_one([4,3,2,1]) == [4,3,2,2]
assert plus_one([9]) == [1,0]
print("All tests passed!")


if __name__ == "__main__":
    print("Solution for Plus One loaded successfully!")
