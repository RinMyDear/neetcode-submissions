class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        length=len(s1)
        count=dict()
        verdict=False
        for letter in s1:
            if letter not in count:
                count[letter]=1
            else:
                count[letter]+=1
        left=0
        right=left+length-1
        window=dict()
        for letter in s2[left:right]:
            if letter not in window:
                window[letter]=1
            else:
                window[letter]+=1
        
        while right<len(s2):
            if s2[right] not in window:
                    window[s2[right]]=1
            else:
                window[s2[right]]+=1
            if window==count:
                verdict=True
                return verdict
            else:
                window[s2[left]]-=1
                if window[s2[left]]==0:
                    del window[s2[left]]
                left+=1
                right+=1

        return verdict