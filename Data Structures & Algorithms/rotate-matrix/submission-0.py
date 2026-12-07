class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        R, C = len(matrix), len(matrix[0])
        '''
        3 4
        1 2

        3 1

        1st col -> 1st row
        '''

        tRow, bRow = 0, R - 1
        while tRow < bRow:
            matrix[tRow], matrix[bRow] = matrix[bRow], matrix[tRow]
            tRow += 1
            bRow -= 1
        
        for r in range(R):
            for c in range(C):
                if r == c:
                    break
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
        
        # print(matrix)

