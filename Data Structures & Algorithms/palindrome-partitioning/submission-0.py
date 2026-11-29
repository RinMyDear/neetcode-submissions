class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def check(str1):
            length=len(str1)
            for i in range(0,(length//2)):
                if str1[i]!=str1[length-1-i]:
                    return False
            return True
        result=[]
        path=[]
        def dfs(n):
            if n==len(s):
                result.append(path.copy())
                #return
            for end in range(n+1,len(s)+1):
                substring=s[n:end]
                if check(substring):
                    path.append(substring)
                    dfs(end)
                    path.pop()
        dfs(0)
        return result
