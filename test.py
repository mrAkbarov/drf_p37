from typing import List


class NeighborSum:

    def __init__(self, grid: List[List[int]]):
        self.grid = grid
        self.n = len(grid)


        self.pos = {}
        for i in range(self.n):
            for j in range(self.n):
                self.pos[grid[i][j]] = (i, j)


    def adjacentSum(self, value: int) -> int:
        i, j = self.pos[value]
        res = 0


        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < self.n and 0 <= nj < self.n:
                res += self.grid[ni][nj]

        return res

    def diagonalSum(self, value: int) -> int:
        i, j = self.pos[value]
        res = 0

        # diagonals
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < self.n and 0 <= nj < self.n:
                res += self.grid[ni][nj]

        return res


if __name__ == "__main__":
    grid = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8]
    ]

    obj = NeighborSum(grid)

    print("adjacentSum(1) =", obj.adjacentSum(1))
    print("adjacentSum(4) =", obj.adjacentSum(4))
    print("diagonalSum(4) =", obj.diagonalSum(4))
    print("diagonalSum(8) =", obj.diagonalSum(8))