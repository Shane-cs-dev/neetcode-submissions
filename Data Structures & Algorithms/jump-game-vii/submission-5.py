class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        # Create queue for BFS
        q = deque([0])
        farthest = 0
        

        while q:
            cur_idx = q.popleft()
            end = min(len(s), cur_idx + maxJump + 1)
            start = max(cur_idx + minJump, farthest + 1)
            for i in range(cur_idx + minJump, end):
                if s[i] == '0':
                    q.append(i)
                    if i == len(s) - 1:
                        return True
            farthest = i + maxJump
        return False
            