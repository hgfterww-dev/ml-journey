class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        sign = -1 if x<0 else 1
        x = abs(x)
        result = 0

        limit = 2**31-1 if sign == 1 else 2**31

        while x > 0:
            digit = x%10
            x = x//10

            if result > limit // 10 or (result == limit // 10 and digit > limit % 10):
                return 0
            result = result * 10 + digit

        result *= sign

        return result