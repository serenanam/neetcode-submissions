class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        R, C = len(matrix), len(matrix[0])
        res = []
        r, c = 0, 0
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0
        while len(res) < R * C:
            res.append(matrix[r][c])
            matrix[r][c] = ".";

            i, j = dirs[d]
            nr, nc = i + r, j + c
            if(nr < 0 or nr >= R or nc < 0 or nc >= C or matrix[nr][nc] == "."):
                d = (d+1) % len(dirs)
                i, j = dirs[d]
            r += i
            c += j
        return res
                
            