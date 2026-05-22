# LeetCode 1: Two Sum
# Difficulty: Easy
# https://leetcode.com/problems/two-sum/

"""
Two Sum - Problem Description

Given the problem constraints, implement an efficient solution.

Time Complexity: O(n)
Space Complexity: O(n)
"""

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

# Test
assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
print("All tests passed!")


if __name__ == "__main__":
    print("Solution for Two Sum loaded successfully!")
