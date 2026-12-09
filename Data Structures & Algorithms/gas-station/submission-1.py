class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)

        # Corner case:
        if sum(gas) < sum(cost):
            return -1
        
        # loop through every index
        for i in range(n):
            if cost[i] > gas[i]:
                continue
            else:
                cur_gas = gas[i] - cost[i]
                j = (i + 1) % n
                if j == i:
                    return i
                while i != j:
                    cur_gas += gas[j]
                    # Sufficient gas to the next station
                    if cur_gas >= cost[j]:
                        cur_gas -= cost[j]
                        j = (j + 1) % n
                        if j == i:
                            return i
                    else:
                        break
        return -1
        
