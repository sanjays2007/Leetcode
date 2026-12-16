class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        
        real = n
        res = 0

        while n > 0:

            d = n % 10
            res = res + math.factorial(d)
            n = n // 10
        
        real=sorted(str(real))
        res=sorted(str(res))
        return(real==res)