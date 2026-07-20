class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for i in range(len(board[0])):
            for j in range(len(board[0])):
                val = board[i][j]

                if val in rows[i] and val != '.':
                    return False
                rows[i].add(val)

                if val in cols[j] and val != '.':
                    return False
                cols[j].add(val)

                if val in boxes[(i//3)*3 + (j//3)] and val != '.':
                    return False
                boxes[(i//3)*3 + (j//3)].add(val)
        
        return True