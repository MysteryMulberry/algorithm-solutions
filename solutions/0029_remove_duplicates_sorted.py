# LeetCode 29: Remove Duplicates from Sorted Array
# Difficulty: Easy
# https://leetcode.com/problems/remove-duplicates-sorted/

"""
Remove Duplicates from Sorted Array - Problem Description

Given the problem constraints, implement an efficient solution.

Time Complexity: O(n)
Space Complexity: O(n)
"""

def remove_duplicates(nums):
    if not nums:
        return 0
    i = 0
    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]
    return i + 1

# Test
nums = [1, 1, 2]
assert remove_duplicates(nums) == 2
print("All tests passed!")


if __name__ == "__main__":
    print("Solution for Remove Duplicates from Sorted Array loaded successfully!")
