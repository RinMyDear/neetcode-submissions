from collections import deque
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        comb={"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        result=deque()
        length=len(digits)
        if length>=1:
            result.extend(list(comb[digits[0]]))
        else:
            return []
        for i in range(1,length):
            newone=comb[digits[i]]
            list1=list(newone)
            current=len(result)
            count=0
            while count<current:
                removed=result.popleft()
                for letter in list1:
                    result.append(removed+letter)
                count+=1
        return list(result)

