class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while True:
            if n in seen:
                return False
            seen.add(n)
            curSum=0
            sN=str(n)
            for i in sN:
                curSum+=(int(i))**2
            if curSum == 1:
                return True
            n=curSum