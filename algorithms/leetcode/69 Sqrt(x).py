class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        n = 0
        while True:
            n += 1
            if n * n > x:
                return n-1
        