class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n=[]
        i=0
        for l in range(len(t)):
            if  i<len(s)and s[i]==t[l]:
                i+=1
        return len(s)==i
        