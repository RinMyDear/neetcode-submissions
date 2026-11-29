class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memory=[2**30]*(amount+1)
        memory[0]=0
        for dp in range(1,amount+1):
            for coin in coins:
                if dp>=coin:
                    memory[dp]=min(memory[dp],memory[dp-coin]+1)
        if memory[-1]==2**30:
            return -1
        return memory[-1]