class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas)<sum(cost):
            return -1
        length=len(gas)
        start=0
        newS=0
        stash=0
        while newS<length:
            stash=stash+gas[newS]-cost[newS]
            if stash<0:
                start=newS+1
                stash=0
            newS+=1
        return start
                    