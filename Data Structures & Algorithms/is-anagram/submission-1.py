from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if Counter(s) != Counter(t):
            return False

        counts = [0] * 26
        for char in s:
            counts[ord(char) - ord('a')] += 1
        for char in t:
            counts[ord(char) - ord('a')] -= 1

        is_valid = all(c == 0 for c in counts)

        return is_valid
        