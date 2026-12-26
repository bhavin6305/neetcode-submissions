class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string="".join(f"{len(w)}#{w}" for w in strs)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        i=0
        ans=[]
        while i<len(s):
            j=i
            while s[j]!='#':
                j+=1
            length=int(s[i:j])
            word=s[j+1:j+length+1]
            ans.append(word)
            i=j+1+length
        return ans       


            
        


