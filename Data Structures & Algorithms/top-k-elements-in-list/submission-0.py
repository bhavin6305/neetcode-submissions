class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen={}
        for num in nums:
                seen[num]=seen.get(num,0)+1;
        result=sorted(seen,key=seen.get,reverse=True)[:k]
        return result