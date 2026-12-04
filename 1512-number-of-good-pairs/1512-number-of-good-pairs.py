class Solution(object):
    def numIdenticalPairs(self, nums):
        c=0
        l=len(nums)
        for i in range(l):
            for j in range(l):
                if nums[i] == nums[j] and i<j:
                    c +=1
        return c
        