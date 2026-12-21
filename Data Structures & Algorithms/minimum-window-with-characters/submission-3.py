from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t=="":
            return ""
        count_t=Counter(t)
        left=0
        points,resLength=[-1,-1],float('inf')
        window=defaultdict(int)
        have,need=0,len(count_t)

        for right in range(len(s)):
            letter=s[right]
            window[letter]+=1

            if letter in count_t and window[letter]==count_t[letter]:
                have+=1
            
            while have==need:
                if (right-left+1)<resLength:
                    resLength=right-left+1
                    points=[left,right]
                window[s[left]]-=1
                if s[left] in count_t and window[s[left]]<count_t[s[left]]:
                    have-=1
                left+=1
        l,r=points
        print(l,r)
        return s[l:r+1] if resLength!=float('inf') else ""
