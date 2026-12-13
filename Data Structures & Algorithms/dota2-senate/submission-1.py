class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)

        # Create 2 queues for both R and Q
        rq, dq = deque(), deque()
        for i, char in enumerate(senate):
            if char == 'R':
                rq.append(i)
            else:
                dq.append(i)       
        # print(rq)
        # print(dq)
        
        while rq and dq:
            # Get the first one
            cur_r = rq.popleft()
            cur_d = dq.popleft()

            # print(f"Current index for R and D: {cur_r}, {cur_d}")
            # Compare and update the queue
            # R wins
            if cur_r < cur_d:
                rq.append(cur_r + n - 1)
                # print(f"Update R {cur_r + n - 1}")
            else:
                dq.append(cur_d + n - 1)
                # print(f"Update D {cur_d + n - 1}")
        
        return "Radiant" if rq else "Dire"
