class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        count={}
        for card in hand:
            if card not in count:
                count[card]=1
            else:
                count[card]+=1
        for start in sorted(count):
            while start in count:
                for i in range(start,start+groupSize):
                    if i in count:
                        count[i]-=1
                        if count[i]==0:
                            del count[i]
                    elif i not in count:
                        return False
        return True