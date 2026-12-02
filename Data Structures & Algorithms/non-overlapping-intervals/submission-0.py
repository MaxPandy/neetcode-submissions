class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        keep,end=0,float('-inf')
        for s,e in intervals:
            if s>=end:
                keep+=1
                end=e
        return len(intervals)-keep