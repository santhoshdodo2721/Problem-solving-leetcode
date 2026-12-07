class Solution(object):
    def sumOfEncryptedInt(self, nums):
        t=0
        for i in (nums):
            s=str(i)
            b=max(s)
            t+=int(b*len(s))
        return t

            
