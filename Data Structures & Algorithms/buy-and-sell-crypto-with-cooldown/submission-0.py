class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        hold,sold,rest=-prices[0],0,0
        for p in prices[1:]:
            hold,sold,rest=max(hold,rest-p),hold+p,max(sold,rest)
        return max(sold,rest)   