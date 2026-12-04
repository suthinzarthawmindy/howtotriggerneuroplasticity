class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # row >> to track row digits
        # col >> to track col digits
        # box >> to track box digits
        row = []
        for _ in range (9):
            row.append(set())
        col = []
        for _ in range (9):
            col.append(set())
        box = []
        for _ in range (9):
            box.append(set())
        
        for r in range (9):
            for c in range (9):
                val = board[r][c]
                if val == ".":
                    continue
                b = (r//3)*3+(c//3)
                if val in row[r] or val in col[c] or val in box[b]:
                    return False
                row[r].add(val)
                col[c].add(val)
                box[b].add(val)
        return True