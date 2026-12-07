class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        R, C = len(matrix), len(matrix[0])
        res = []
        r, c = 0, 0
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0
        while len(res) < R * C:
            while r < R and r >= 0 and c < C and c >= 0 and matrix[r][c] != ".":
                res.append(matrix[r][c])
                matrix[r][c] = ".";
                nr, nc = dirs[d]
                r += nr
                c += nc
            nr, nc = dirs[d]
            r -= nr
            c -= nc
            d += 1
            if(d == len(dirs)):
                d = 0
            nr, nc = dirs[d]
            r += nr
            c += nc
        # print(res)
        return res
                
            