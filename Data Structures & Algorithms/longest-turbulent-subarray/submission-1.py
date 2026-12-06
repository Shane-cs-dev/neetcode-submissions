class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        # Define variables
        cnt, res = 0, 0
        sign = -1 # Sign: 1 -> next round is <, Sign: 0 -> next round is >

        for i in range(len(arr) - 1):
            if arr[i] > arr[i + 1]:
                cnt = cnt + 1 if sign == 0 else 1
                sign = 1
            elif arr[i] < arr[i + 1]:
                cnt = cnt + 1 if sign == 1 else 1
                sign = 0
            else:
                cnt = 0
                sign = -1
            res = max(res, cnt)

        return res + 1