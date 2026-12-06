class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=''.join(ch for ch in s if ch.isalnum())
        s=s.lower()
        i=0
        j=len(s)-1
        print(s,j)
        while i<=j:
            if ord(s[i])<97 and ord(s[i])>122:
                i+=1
            if ord(s[j])<97 and ord(s[j])>122:
                j-=1
                print(j)
            if s[i]==s[j]:
                i+=1
                j-=1
            else:
                return False
        return True
        