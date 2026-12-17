class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        result=[]
        path=[]
        if digits=="":
            return result
        letterbook={"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        def dfs(index):
            if index==len(digits):
                result.append("".join(path.copy()))
                return
            for letter in letterbook[digits[index]]:
                path.append(letter)
                dfs(index+1)
                path.pop()
        dfs(0)
        return result
            