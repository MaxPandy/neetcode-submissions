class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        projects=sorted(zip(capital, profits))
        avail=[]
        i,n=0,len(projects)
        for _ in range(k):
            while i<n and projects[i][0]<=w:
                heapq.heappush(avail,-projects[i][1])
                i+=1
            if not avail:
                break
            w-=heapq.heappop(avail)
        return w