class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # Define the size of the triplets
        r, c = len(triplets), len(triplets[0])
        n = len(target)
        i, temp = 0, -1

        # Loop through the 
        for i in range(c):
            for j in range(r):
                temp = max(temp, triplets[j][i])
            # If it doesn't match
            if temp != target[i]:
                return False
            # Update the temp and index
            i += 1
            temp = -1
        return True