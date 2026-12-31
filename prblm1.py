
class Solution(object):
    def subtractProductAndSum(self, n):
        total= 0
        total1=1
        while n>0:
            a = n%10
            total+=a
            total1*=a
            n = n//10
        return total1 - total