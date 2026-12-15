class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])

        minutes=0
        fresh=0
        queue=deque()
        dirs=[(-1, 0), (0, -1), (1, 0), (0, 1)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append([i, j])
                elif grid[i][j]==1:
                    fresh+=1

        if fresh == 0:
            return 0

        while queue and fresh>0:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for di, dj in dirs:
                    ni, nj = r+di, c+dj
                    if 0<=ni<m and 0<=nj<n and grid[ni][nj]==1:
                        grid[ni][nj]=2
                        queue.append([ni, nj])
                        fresh-=1
            minutes+=1

        return minutes if fresh == 0 else -1

