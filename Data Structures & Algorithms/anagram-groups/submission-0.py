class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l1={}
        for str in strs:
            s="".join(sorted(str))
            if s not in l1:
                l1[s]=[]
            l1[s].append(str)
        return list(l1.values())
            