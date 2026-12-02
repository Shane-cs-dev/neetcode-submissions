class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # Create varaibales to track the local and global max and min value
        cur_max, cur_min = 0, 0
        glo_max, glo_min = nums[0], nums[0]

        # Loop through the nums and calculate the total
        total = 0
        for num in nums:
            cur_max = max(num, cur_max + num)
            glo_max = max(glo_max, cur_max)
            cur_min = min(num, cur_min + num)
            glo_min = min(glo_min, cur_min)
            total += num

        return max(glo_max, total - glo_min) if glo_max > 0 else glo_max
