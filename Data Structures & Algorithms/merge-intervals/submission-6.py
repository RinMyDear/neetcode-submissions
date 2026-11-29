class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        result=[]
        intervals.sort(key=lambda x:x[0])
        length=len(intervals)
        for index in range(length):
            if index==0:
                result.append(intervals[index])
            else:
                if result[-1][1]>=intervals[index][0]:
                    temp=result.pop()
                    result.append([temp[0],max(intervals[index][1],temp[1])])
                else:
                    result.append(intervals[index])
        return result