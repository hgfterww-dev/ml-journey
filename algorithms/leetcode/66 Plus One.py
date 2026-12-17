class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        digits[-1] += 1
        for n in range(1, len(digits)+1):
            if digits[-n] == 10:
                if len(digits) == n:
                    digits.insert(0,1)
                    digits[1] = 0
                    break
                else:
                    digits[-n-1] += 1
                    digits[-n] = 0
            else:
                break
        return digits