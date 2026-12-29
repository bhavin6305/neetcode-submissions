class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        fix=0
        nums.sort()
        res=[]
        for i,n in enumerate(nums):
            if i>0 and nums[i]==nums[i-1]:
                continue
            right=len(nums)-1
            fix=nums[i]
            left=i+1
            
            while left<right:
                sum=nums[left]+nums[right]
                if sum<-fix:
                    left+=1
                elif sum>-fix:
                    right-=1
                else:
                    res.append([fix,nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
        return res
                











                


            
