from heapq import heappush,heappop
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.newnum=[]
        self.k=k
        for i in nums:
            if len(self.newnum)<k:
                heappush(self.newnum,i)
            elif len(self.newnum)==k:
                if self.newnum[0]>=i:
                    pass
                elif self.newnum[0]<i:
                    heappop(self.newnum)
                    heappush(self.newnum,i)

    def add(self, val: int) -> int:
        if len(self.newnum)<self.k:
            heappush(self.newnum,val)
        elif len(self.newnum)==self.k:
            if val>self.newnum[0]:
                heappop(self.newnum)
                heappush(self.newnum,val)
        return self.newnum[0]
