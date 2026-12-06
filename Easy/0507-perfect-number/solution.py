class Solution(object):
    def checkPerfectNumber(self, num):
        if num <= 1:
            return False
        
        sum_divisors = 1
        i = 2
        while i * i <= num:
            if num % i == 0:
                sum_divisors += i
                pair = num // i
                if pair != i:
                    sum_divisors += pair
            i += 1
        
        return sum_divisors == num
