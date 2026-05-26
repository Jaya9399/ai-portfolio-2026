class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low, high = prices[0],0
        for price in prices:
            if price<low:
                low = price
            elif price-low > high:
                high = price-low
        return high