from heapq import heappush,heappop
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap=[]
        #left=0
        right=k-1
        result=[]
        for i in range(k-1):
            heappush(heap,[-nums[i],i])
        
        while right<len(nums):
            heappush(heap,[-nums[right],right])
            while heap[0][1]<(right-k+1):
                heappop(heap)
            result.append(-heap[0][0])
            #left+=1
            right+=1
        return result
