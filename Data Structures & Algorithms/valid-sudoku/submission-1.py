class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowset = collections.defaultdict(set)
        colset = collections.defaultdict(set)
        areaset = collections.defaultdict(set)
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                #check invalid
                if (board[i][j] in rowset[i]) or (board[i][j] in colset[j]) or (board[i][j] in areaset[(i // 3, j //3)]):
                    return False
                rowset[i].add(board[i][j])
                colset[j].add(board[i][j])
                areaset[(i // 3, j //3)].add(board[i][j])
        return True