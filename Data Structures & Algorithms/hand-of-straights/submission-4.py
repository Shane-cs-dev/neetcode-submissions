class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # Corner case
        if len(hand) % groupSize != 0:
            return False

        # Build the min_heap
        count = Counter(hand)
        min_heap = []
        for key, val in count.items():
            heapq.heappush(min_heap, (key, val))
        
        # temp_heap = min_heap
        # while min_heap:
        #     card, cnt = heapq.heappop(temp_heap)
        #     print(f"{card}: {cnt}")
        
        while min_heap:
            temp = deque()
            while min_heap and len(temp) < groupSize:
                card, cnt = heapq.heappop(min_heap)
                # if the temp is empty
                if not temp:
                    temp.append((card, cnt - 1))
                else:
                    # Check if card number is consecutively
                    if temp[-1][0] + 1 != card:
                        return False
                    else:
                        temp.append((card, cnt - 1))
            # print(f"{temp}")
            if len(temp) != groupSize:
                return False
            
            while temp:
                card, cnt = temp.popleft()
                if cnt > 0:
                    heapq.heappush(min_heap, (card, cnt))

        return True

                
