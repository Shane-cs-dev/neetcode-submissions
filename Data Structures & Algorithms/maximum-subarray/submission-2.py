class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sub, cur_sum = float('-inf'), 0
        for num in nums:
            if cur_sum < 0 and num > cur_sum:
                cur_sum = num
            else:
                cur_sum += num
            # print(f"Current sum: {cur_sum}")
            max_sub = max(max_sub, cur_sum)
        return max_sub
