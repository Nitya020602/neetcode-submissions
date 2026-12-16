class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        common={}
        for letter in s :
            if letter in common:
                common[letter]+=1
            else:
                common[letter]=1
        for letter in t :
            if letter in common:
                common[letter]-=1
                if common[letter]==0:
                    del common[letter]
            else:
                return False
        if not common:
            return True
        return False