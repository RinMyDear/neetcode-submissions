class Solution:
    def maxArea(self, heights: List[int]) -> int:
        p1=0
        p2=len(heights)-1
        result=[]
        while p1<p2:
            r1=(p2-p1)*min(heights[p1],heights[p2])
            result.append(r1)
            if heights[p1]>=heights[p2]:
                p2-=1
            elif heights[p2]>heights[p1]:
                p1+=1
        return max(result)