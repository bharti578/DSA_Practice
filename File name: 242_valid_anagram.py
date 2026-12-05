# LeetCode 242 - Valid Anagram
# Difficulty: Easy

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
