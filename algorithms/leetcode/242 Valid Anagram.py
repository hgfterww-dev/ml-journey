from collections import defaultdict
class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False
        letters = defaultdict(int)
        for char in s:
            letters[char] += 1
        for char in t:
            if not letters[char]:
                return False
            letters[char] -=1
        return True