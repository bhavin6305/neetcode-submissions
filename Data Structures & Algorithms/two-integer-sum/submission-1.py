class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result=[]
        for i,e in enumerate(nums):
            temp=target-e
            if temp in nums:
                j=nums.index(temp)
                if i!=j:
                    result.extend(sorted([i,j]))
                    return result
                continue