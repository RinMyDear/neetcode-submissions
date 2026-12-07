class StockSpanner:

    def __init__(self):
        self.stack=[]

    def next(self, price: int) -> int:
        current=1
        while self.stack and price>=self.stack[-1][0]:
            lastprice,span=self.stack.pop()
            current+=span
        self.stack.append((price,current))
        return current



# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)