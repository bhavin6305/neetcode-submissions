class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left=0
        right=len(numbers)-1
        for i,n in enumerate(numbers):
            sum=0
            sum=numbers[left]+numbers[right]
            if left!=right:
               if sum>target:
                 right-=1
               elif sum<target:
                 left+=1
               else:
                 list=[left+1,right+1]
        return list
                



            
            

        