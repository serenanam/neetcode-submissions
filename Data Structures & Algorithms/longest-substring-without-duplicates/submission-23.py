class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = {}
        l = 0
        longest = 0
        for r in range(len(s)):
            if s[r] in chars and l <= chars[s[r]]:
                l = chars[s[r]] + 1
            chars[s[r]] = r
            # print(l, r, r - l + 1)
            longest = max(longest, r - l + 1)
        return longest