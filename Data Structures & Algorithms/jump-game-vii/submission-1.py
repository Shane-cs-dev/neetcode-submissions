class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        # Create left and right pointer
        left = right = 0
        
        while right < len(s) - 1:
            reachable = False
            max_idx = 0
            for i in range(left, right + 1):
                if s[i] == '0':
                    for j in range(minJump, maxJump + 1):
                        if i + j < len(s) and s[i + j] == '0':
                            max_idx = max(max_idx, i + j)
                            reachable = True
            if not reachable:
                return False
            # Update the index
            left = right + 1
            right = max_idx
        return True
