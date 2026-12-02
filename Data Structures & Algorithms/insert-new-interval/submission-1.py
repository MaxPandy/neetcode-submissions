class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i=0
        res=[]
        while i<len(intervals) and intervals[i][1]<newInterval[0]:
            res.append(intervals[i])
            i+=1
        while i<len(intervals) and intervals[i][0]<=newInterval[1]:
            left=min(intervals[i][0],newInterval[0])
            right=max(intervals[i][1],newInterval[1])
            newInterval=[left,right]
            i+=1
        res.append(newInterval)
        res.extend(intervals[i:])
        return res
        