class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
       num = []
       for i in nums:
        if i not in num:
            num.append(i)
       l=len(nums)
       l1=len(num)
       if l == l1:
         return False
       else:
          return True
        