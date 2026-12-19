class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=''.join(ch for ch in s if ch.isalnum())
        s=s.lower()
        i=0
        j=len(s)-1
        print(s,j)
        while i<=j:
            if (ord(s[i])<97 or ord(s[i])>122) and (ord(s[i])<48 or ord(s[i])>57):
                i+=1
            if (ord(s[j])<97 or ord(s[j])>122) and (ord(s[j])<48 or ord(s[j])>57):
                j-=1
            if s[i]==s[j]:
                i+=1
                j-=1
            else:
                return False
        return True
        