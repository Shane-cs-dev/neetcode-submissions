class Solution:
    def checkValidString(self, s: str) -> bool:
        left_max = left_min = 0
        for char in s:
            if char == '(':
                left_max += 1
                left_min += 1
            elif char == ')':
                left_max -= 1
                left_min = max(left_min - 1, 0)
            else:
                left_max += 1
                left_min = max(left_min - 1, 0)
            # if left_min < 0:
            #     return False
            
        return left_min == 0
                