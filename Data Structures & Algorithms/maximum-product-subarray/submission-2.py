class Solution:

    def maxProduct(self, nums: List[int]) -> int:
        best=cur_min=cur_max=nums[0]
        for x in nums[1:]:
            candidates=(x,cur_min*x,cur_max*x)
            cur_min=min(candidates)
            cur_max=max(candidates)
            best=max(best,cur_max)
        return best
                        

