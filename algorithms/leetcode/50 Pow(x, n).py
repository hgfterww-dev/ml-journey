class Solution(object):
    def myPow(self, x, n):
        negative_power = n < 0
        n = abs(n)

        result = 1.0
        base = x

        while n > 0:
            if n % 2 == 1:
                result *= base

            base *= base
            n //= 2

        return 1.0 / result if negative_power else result