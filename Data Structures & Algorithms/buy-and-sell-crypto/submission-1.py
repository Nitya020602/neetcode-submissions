class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minBuy=prices[0]
        result=0
        i=0
        while i<len(prices):
            if minBuy>prices[i]:
                minBuy=prices[i]
            result=max(result,prices[i]-minBuy)
            i+=1
        return result 