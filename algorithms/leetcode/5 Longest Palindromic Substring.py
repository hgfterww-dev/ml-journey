class Solution(object):
    def longestPalindrome(self, s):
        best_start = 0
        best_length = 0

        for center in range(len(s)):
            left = right = center
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > best_length:
                    best_start = left
                    best_length = right - left + 1
                left -= 1
                right += 1

            left, right = center, center + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > best_length:
                    best_start = left
                    best_length = right - left + 1
                left -= 1
                right += 1

        return s[best_start:best_start + best_length]