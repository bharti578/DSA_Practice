# LeetCode 136 - Single Number
# Difficulty: Easy
# Approach: XOR
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0

        for i in nums:
            result = result ^ i

        return result
