class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        match = [False] * 3
        for t in triplets:
            # Skip the t that has num bigger than target
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            for i in range(len(t)):
                if t[i] == target[i]:
                    match[i] = True
        return all(match)

            