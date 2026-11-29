class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sub, cur_sum = float('-inf'), 0
        for num in nums:
            if num > cur_sum:
                cur_sum = num
            else:
                cur_sum += num
            max_sub = max(max_sub, cur_sum)
        return max_sub
