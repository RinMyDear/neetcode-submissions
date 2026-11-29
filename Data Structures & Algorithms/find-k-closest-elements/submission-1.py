class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        newarr=[]
        for number in arr:
            newarr.append([abs(number-x),number])
        newarr.sort(key=lambda x:(x[0],x[1]))
        result=[]
        for i in range(k):
            result.append(newarr[i][1])
        result.sort()
        return result