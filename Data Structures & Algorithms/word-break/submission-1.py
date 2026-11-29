class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        length=len(s)
        dp=[False]*(length+1)
        dp[0]=True
        wordset=set(wordDict)
        for index in range(length):
            for j in range(0,index+1):
                if dp[j]==True and s[j:index+1] in wordset:
                    dp[index+1]=True
                    break
        return dp[-1]