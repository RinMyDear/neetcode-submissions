class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tcount=dict()
        window=dict()
        for letter in t:
            if letter not in tcount:
                tcount[letter]=1
            else:
                tcount[letter]+=1
        required=len(tcount)
        formed=0
        left=0
        right=0
        minlen=2**30
        start=0


        while right<len(s):
            if s[right] not in window:
                window[s[right]]=1
            else:
                window[s[right]]+=1
            if s[right] in tcount and window[s[right]]==tcount[s[right]]:
                formed+=1
            while formed==required:
                if (right-left+1)<minlen:
                    start=left
                    minlen=right-left+1
                window[s[left]]-=1
                if s[left] in tcount and window[s[left]]<tcount[s[left]]:
                    formed-=1
                left+=1
            right+=1
        
        if minlen==2**30:
            return ""
        return s[start:start+minlen]