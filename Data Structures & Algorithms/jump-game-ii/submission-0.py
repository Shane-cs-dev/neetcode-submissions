class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        left = right = 0

        while right < len(nums) - 1:
            farthest = 0
            for j in range(left, right + 1):
                farthest = max(farthest, j + nums[j])
            left = right + 1
            right = farthest
            res += 1
        return res

