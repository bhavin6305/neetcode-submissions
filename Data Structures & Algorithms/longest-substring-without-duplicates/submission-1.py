class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict={}
        max_len=0
        left,right=0,0
        while right<len(s):
            if s[right] in dict:
                left=max(left,dict[s[right]]+1)
            dict[s[right]]=right
            right+=1
            max_len=max(max_len,(right-left))
        return max_len

          
