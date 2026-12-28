class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a=set()
        for l in nums:
            if l in a:
                return True
            a.add(l)
        return False