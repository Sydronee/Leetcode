class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:
        res = []
        def dfs(curr, length):
            if length == n:
                res.append(curr)
                return
            
            nextDigits={(curr%10)+k,(curr%10)-k}
            for j in nextDigits:
                if 0<=j<=9:
                    dfs(curr*10+j, length+1)

        for i in range(1,10):
            dfs(i, 1)
        return res