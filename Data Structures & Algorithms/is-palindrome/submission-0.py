class Solution:
    def isPalindrome(self, s: str) -> bool:
        examined=[]
        for i in range(len(s)):
            if s[i].isalnum()==True:
                examined.append(s[i].lower())
        p1=0
        p2=len(examined)-1
        signal=True
        while p1<p2:
            if examined[p1]==examined[p2]:
                p1+=1
                p2-=1
                continue
            else:
                signal=False
                break
        return signal==True
                