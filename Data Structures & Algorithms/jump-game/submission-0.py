class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        i = 0
        while i <= len(nums):
            # If the step is 0
            if nums[i] == 0 and i == len(nums) - 1:
                return True
            if nums[i] == 0:
                return False
            
            # If the step is not 0
            print(f"Current index: {i}")
            i += nums[i]
            print(f"Update to index: {i}")
        return True