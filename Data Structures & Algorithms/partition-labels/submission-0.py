class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # Build a map that track the char to the last index
        last_idx = {}
        for i, char in enumerate(s):
            last_idx[char] = i
        
        # print(last_idx)

        # Loop through the string s and update the last index
        res = []
        end, size = 0, 0
        for i in range(len(s)):
            size += 1
            end = max(end, last_idx[s[i]])

            if end == i:
                res.append(size)
                end = 0
                size = 0
        return res