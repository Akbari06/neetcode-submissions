class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        curr_end = 0
        furthest = 0

        for i in range(len(nums)-1):
            furthest = max(furthest, i + nums[i])

            if i == curr_end:
                curr_end = furthest
                res+=1

        
        return res