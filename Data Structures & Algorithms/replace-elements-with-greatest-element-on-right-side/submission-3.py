class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        num=[]
        l=len(arr)
        for i in range(l-1):
            num.append(max(arr[i+1:]))
        num.append(-1)
        return num
