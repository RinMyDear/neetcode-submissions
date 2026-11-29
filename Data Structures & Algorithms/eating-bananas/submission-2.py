import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles=sorted(piles)
        left=1
        right=piles[-1]
        while left<right:
            mid=(left+right)//2
            hour=0
            for pile in piles:
                hour+=math.ceil(pile/mid)
            if hour>h:
                left=mid+1
            else:
                right=mid
        return left