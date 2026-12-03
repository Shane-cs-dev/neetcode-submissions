class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        cash = defaultdict(int)
        for bill in bills:
            # condition for 5 dollars
            if bill == 5:
                cash[5] += 1
                continue
            # Condition for 10 and 20 dollars
            else:
                temp = bill
                # Update for the cash
                while bill > 5:
                    # print(f"Current bill: {int(bill)}, {cash}")
                    if cash[10] - 1 >= 0:
                        cash[10] -= 1
                        bill -= 10
                    if cash[5] - 1 >= 0:
                        cash[5] -= 1
                        bill -= 5
                    else:
                        return False
                cash[temp] += 1
        return True
                

        