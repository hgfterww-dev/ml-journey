class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        previous = 0
        sums = 0
        values = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        for j in s:
            current = values[j]
            if current <= previous:
                sums += current
            else:
                sums += current - previous*2
            previous = current
        return sums
        