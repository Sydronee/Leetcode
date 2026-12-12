class Solution:
    def maxDistance(self, colors: list[int]) -> int:
        maxDistance=0
        for i in range(0, len(colors)):
            for j in range(len(colors)-1, -1, -1):
                if colors[i]!=colors[j]:
                    maxDistance=max(maxDistance, abs(i-j))

        return maxDistance