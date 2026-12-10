class Solution(object):
    def isIsomorphic(self, s, t):
        if len(s)!=len(t):
            return False
        for i in range(len(s)):
            if s.find(s[i])!=t.find(t[i]):
                return False
        return True
        