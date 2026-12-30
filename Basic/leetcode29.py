
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:

        INT_MAX = 2147483647
        INT_MIN = -2147483648

        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        negative = (dividend < 0) != (divisor < 0)

        a = abs(dividend)
        b = abs(divisor)

        quotient = 0

        while a >= b:

            temp = b
            count = 1

            # Double divisor using addition
            while a >= temp + temp:
                temp = temp + temp
                count = count + count

            a = a - temp
            quotient = quotient + count

        return -quotient if negative else quotient
