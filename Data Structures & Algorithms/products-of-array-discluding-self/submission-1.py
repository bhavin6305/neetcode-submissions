class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result=[1]*len(nums)
        left_products=1
        for i in range(len(nums)):
            result[i]=left_products
            left_products=left_products*nums[i]
        right_products=1
        for i in range(len(nums)-1,-1,-1): 
            result[i]=result[i]*right_products
            right_products=right_products*nums[i]  
        return result
