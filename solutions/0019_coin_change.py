# LeetCode 19: Coin Change
# Difficulty: Medium
# https://leetcode.com/problems/coin-change/

"""
Coin Change - Problem Description

Given the problem constraints, implement an efficient solution.

Time Complexity: O(n)
Space Complexity: O(n)
"""

def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1

# Test
assert coin_change([1,2,5], 11) == 3
assert coin_change([2], 3) == -1
print("All tests passed!")


if __name__ == "__main__":
    print("Solution for Coin Change loaded successfully!")
