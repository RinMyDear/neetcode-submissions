class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize!=0:
            return False
        f=dict()
        for number in hand:
            if number not in f:
                f[number]=1
            else:
                f[number]+=1
        
        
        for num in sorted(f.keys()):
            freq=f[num]
            if freq>0:
                for nextnum in range(num+1,num+groupSize):
                    if nextnum in f and f[nextnum]>=freq:
                        f[nextnum]-=freq
                    else:
                        return False
        return True