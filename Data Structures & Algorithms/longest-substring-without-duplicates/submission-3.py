class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0

        window = set()
        length = float('-inf')

        while r < len(s):
            while s[r] in window:
                window.remove(s[l])
                l += 1

            window.add(s[r])
            length = max(length, len(window))

            r += 1

        return 0 if length == float('-inf') else length