class Solution(object):
    def addBinary(self, a, b):
        """
        :type a: str
        :type b: str
        :rtype: str
        """
        def intToBinary(a):
            b = ""
            if not a:
                return "0"
            while a:
                b += str(a%2)
                a //= 2
            return b[::-1]    
        def BinaryToInt(b):
            a = 0
            for q in range(1, len(b)+1):
                a += int(b[-q]) * (2**(q-1))
            return a
        return intToBinary(BinaryToInt(a) + BinaryToInt(b))