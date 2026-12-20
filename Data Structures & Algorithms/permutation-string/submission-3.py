from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        i=0
        found=0
        while i<len(s2):
            counter_s1=Counter(s1)
            if s2[i] not in counter_s1:
                i+=1
            else:
                j=i
                while j<len(s2) and (s2[j] in counter_s1):
                    counter_s1[s2[j]]-=1
                    if counter_s1[s2[j]]==0:
                        del counter_s1[s2[j]]
                    if not counter_s1:
                        found=1
                    j+=1
                i+=1
        if found!=0:
            return True
        return False