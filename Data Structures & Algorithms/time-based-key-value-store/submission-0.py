class TimeMap:

    def __init__(self):
        self.store=dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key]=[[value,timestamp]]
        else:
            self.store[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        else:
            thelist=self.store[key]
            left=0
            right=len(thelist)-1
            mid=(left+right)//2
            result=""
            while left<=right:
                if thelist[mid][1]<=timestamp:
                    result=thelist[mid][0]
                if thelist[mid][1]==timestamp:
                    return result
                if thelist[mid][1]<timestamp:
                    left=mid+1
                    mid=(left+right)//2
                elif thelist[mid][1]>timestamp:
                    right=mid-1
                    mid=(left+right)//2
            return result

