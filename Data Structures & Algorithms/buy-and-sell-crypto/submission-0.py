class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # store maximum profit
        max_profit = 0

        # init two pointers
        left = 0
        right = 1

        # iterate through selling days
        while right < len(prices):
        # update pointers if cheaper price found
            if prices[right] < prices[left]:
                left = right
            else:
                profit = prices[right] - prices[left]

                if profit > max_profit:
                    max_profit = profit
            
            right += 1

        return max_profit


