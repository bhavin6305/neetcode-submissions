class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict={}
        max_len=0
        left,right=0,0
        while right<len(s):
            if s[right] in dict:
                left=max(left,dict[s[right]]+1)
            dict[s[right]]=right
            max_len=max(max_len,(right-left+1))
            right+=1
        return max_len

          
