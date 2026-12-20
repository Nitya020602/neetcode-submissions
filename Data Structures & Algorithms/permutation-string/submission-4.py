from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        c1=[0]*26
        c2=[0]*26
        for i in range(len(s1)):
            c1[ord(s1[i])-ord('a')]+=1
            c2[ord(s2[i])-ord('a')]+=1
        matching=0
        for i in range(26):
            if c1[i]==c2[i]:
                matching+=1
        left=0
        for right in range(len(s1),len(s2)):
            if matching==26:
                return True
            index=ord(s2[right])-ord('a')
            c2[index]+=1
            if c1[index]==c2[index]:
                matching+=1
            elif c1[index]+1 == c2[index]:
                matching-=1
            
            index=ord(s2[left])-ord('a')
            c2[index]-=1
            if c1[index] == c2[index]:
                matching+=1
            elif c1[index]-1 == c2[index]:
                matching-=1
            left+=1
        return matching==26
