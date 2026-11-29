class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d1={}
        for letter in s1:
            d1[letter]=d1.get(letter,0)+1
        left=0
        d2={}
        for right in range(len(s2)):
            d2[s2[right]]=d2.get(s2[right],0)+1
            if right-left+1>len(s1):
                d2[s2[left]]-=1
                if d2[s2[left]]==0:
                    del d2[s2[left]]
                left+=1
            if d2==d1:
                return True
        return False