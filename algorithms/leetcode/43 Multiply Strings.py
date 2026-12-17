class Solution(object):
    def multiply(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        def str_to_digits(num):
            digits = []
            for q in range(len(num)-1,-1,-1):
                digits.append(ord(num[q]) - ord('0'))
            digits.reverse()
            return digits
        def multiply(num1,num2):
            if all(digit == 0 for digit in num1) or all(digit == 0 for digit in num2):
                return "0"
            output = [0 for i in range(len(num1+num2))]
            for i in range(len(num1)-1,-1,-1):
                for j in range(len(num2)-1,-1,-1):
                    pos = i+j+1
                    value = num1[i]*num2[j] + output[pos]
                    output[pos] = value % 10
                    output[pos-1] += value // 10
            result = ""
            started = False
            for digit in output:
                if digit != 0:
                    started = True
                if started:
                    result += str(digit)
            return result
        return multiply(str_to_digits(num1), str_to_digits(num2)) 