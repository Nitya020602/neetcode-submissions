class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter=defaultdict(int)
        result=0
        i,j=0,0
        count=0
        while j<len(s):
            counter[s[j]]+=1
            count=max(count,counter[s[j]])
            
            while (j-i+1)-count>k:
                counter[s[i]]-=1
                i+=1
            result=max(result,j-i+1)
            j+=1
        return result
