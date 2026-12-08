class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen={}
        result=0
        left=0
        for right,letter in enumerate(s):
            if letter in seen:
                left=max(seen[letter]+1,left)
            seen[letter]=right
            result=max(result,right-left+1)
        return result