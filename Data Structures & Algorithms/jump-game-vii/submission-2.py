class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        # Create queue for BFS
        q = deque()
        q.append(0)
        visited = set()
        visited.add(0)

        while q:
            cur_idx = q.popleft()
            end = min(len(s), cur_idx + maxJump + 1)
            for i in range(cur_idx + minJump, end):
                if s[i] == '0' and i not in visited:
                    visited.add(i)
                    q.append(i)
                    if i == len(s) - 1:
                        return True
        return False
            