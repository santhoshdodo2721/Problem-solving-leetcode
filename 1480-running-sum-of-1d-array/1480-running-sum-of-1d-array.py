class Solution(object):
    def runningSum(self, nums):
        r=[]
        sum=0
        for i in range(0,len(nums)):
            r.append(sum+nums[i])
            sum=r[i]
        return r
        