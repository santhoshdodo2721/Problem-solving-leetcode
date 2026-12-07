class Solution(object):
    def totalMoney(self, n):
        t=0
        for day in range(n):
            t=t+(day//7+1)  + day %7
        return t
        