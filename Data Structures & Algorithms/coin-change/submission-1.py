class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memory={}
        if amount==0:
            return 0
        def search(num):
            result=2**30
            if num in memory:
                return memory[num]
            if num in coins:
                memory[num]=1
                return 1
            if num<0:
                return result
            for coin in coins:
                result=min(result,search(num-coin)+1)
            memory[num]=result
            return result
        if search(amount)==2**30:
            return -1
        else:
            return search(amount)