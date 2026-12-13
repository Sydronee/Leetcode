class Solution:
    def rotateTheBox(self, boxGrid: list[list[str]]) -> list[list[str]]:
        m=len(boxGrid)
        n=len(boxGrid[0])
        rotatedBox=[["" for i in range(m)] for i in range(n)]

        for i in range(n):
            for j in range(m):
                rotatedBox[i][j] = boxGrid[m-1-j][i]
        
        for col in range(m):
            empty_spot = n - 1
            for row in range(n - 1, -1, -1):
                cell = rotatedBox[row][col]
                if cell == "*":
                    empty_spot = row - 1
                elif cell == "#":
                    rotatedBox[empty_spot][col] = "#"
                    if row != empty_spot:
                        rotatedBox[row][col] = "."
                    empty_spot -= 1
                else:
                    rotatedBox[row][col] = "."

        return rotatedBox