class MedianFinder:

    def __init__(self):
        self.maxh=[]
        self.minh=[]    

    def addNum(self, num: int) -> None:
        if not self.minh or num>self.minh[0]:
            heapq.heappush(self.minh,num)
        else:
            heapq.heappush(self.maxh,-num)
        
        if len(self.maxh)-len(self.minh)>1:
            el=-heapq.heappop(self.maxh)
            heapq.heappush(self.minh,el)
        elif len(self.minh)-len(self.maxh)>1:
            el=heapq.heappop(self.minh)
            heapq.heappush(self.maxh,-el)


    def findMedian(self) -> float:
        if not self.maxh:
            return self.minh[0]
        elif (len(self.maxh)+len(self.minh))%2==1:
            return -self.maxh[0] if len(self.maxh)>len(self.minh) else self.minh[0]
        return (self.minh[0]-self.maxh[0])/2
        
        