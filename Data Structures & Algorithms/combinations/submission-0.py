class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result=[]
        path=[]
        def search(num):
            if len(path)==k:
                result.append(path.copy())
                return
            for i in range(num+1,n+1):
                path.append(i)
                search(i)
                path.pop()
        search(0)
        return result