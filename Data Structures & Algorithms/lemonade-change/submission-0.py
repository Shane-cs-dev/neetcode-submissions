class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        cur_cash = bills[0]
        
        for bill in bills[1:]:
            if bill - 5 > cur_cash:
                return False
            # Update the cash
            if bill == 5:
                cur_cash += bill
            else:
                cur_cash += (bill - 5)
        return True