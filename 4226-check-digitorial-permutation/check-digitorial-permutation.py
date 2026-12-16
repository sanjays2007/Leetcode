class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        real = n
        res = 0

        while n > 0:
            d = n % 10
            # res=res+math.factorial(d)
            fact = 1
            for k in range(1, d + 1):
                fact = fact * k
            res = res + fact
            n = n // 10

        real = sorted(str(real))
        res = sorted(str(res))
        return real == res