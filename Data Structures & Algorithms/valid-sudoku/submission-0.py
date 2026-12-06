class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            seen=set()
            for cell in range(9):
                if board[row][cell]==".":
                    continue
                if board[row][cell] in seen:
                    return False
                seen.add(board[row][cell])
        for col in range(9):
            seen=set()
            for cell in range(9):
                if board[cell][col]=='.':
                    continue
                if board[cell][col] in seen:
                    return False
                seen.add(board[cell][col])
        for square in range(9):
            seen=set()
            for i in range(3):
                for j in range(3):
                    row=(square//3)*3+i
                    col=(square%3)*3+j
                    if board[row][col]=='.':
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])
        return True
        


