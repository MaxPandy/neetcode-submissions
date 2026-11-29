class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count={}
        i=0
        best=0
        max_char=0
        for j,c in enumerate(s):
            count[c]=1+count.get(c,0)
            max_char=max(max_char,count[c])
            while (j-i+1)-max_char>k:
                count[s[i]]-=1
                i+=1
            best=max(best,j-i+1)
        return best
            