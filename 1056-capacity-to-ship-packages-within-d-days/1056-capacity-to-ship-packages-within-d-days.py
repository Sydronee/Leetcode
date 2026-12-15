class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        totalSum=sum(weights)

        def check(w):
            curSum=0
            daysCheck=1
            for i in weights:
                if curSum+i>w:
                    daysCheck+=1
                    curSum=i
                    continue
                curSum+=i
            return days>=daysCheck
        
        res=float("inf")
        low, high = max(weights), totalSum
        while low<=high:
            mid=(low+high)//2

            if check(mid):
                res=mid
                high=mid-1
            else:
                low=mid+1
        return res