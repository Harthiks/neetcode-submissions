class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        l=len(nums)
        ans=[]
        for i in range(l):
            ans.insert(i,nums[i])
            ans.insert(i+l,nums[i])
        return ans
        
        