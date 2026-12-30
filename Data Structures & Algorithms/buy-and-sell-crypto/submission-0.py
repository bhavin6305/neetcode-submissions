class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price=float('inf')
        max_profit=float('-inf')
        for day,price in enumerate(prices):
            min_price=min(min_price,prices[day])
            max_profit=max(max_profit,(prices[day]-min_price))
        return max_profit