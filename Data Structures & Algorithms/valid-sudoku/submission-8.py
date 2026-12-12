class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        lenRow, lenCol = len(board), len(board)

        # key = (r/3, c/3), value = board[r][c]
        hashGrid = {(i,j):set() for i in range(3) for j in range(3)}
        # print(hashGrid)

        # check for row hash
        for r in range(lenRow):
            hashRow = set()
            for c in range(lenCol):
                # if board[r][c] in hashRow:
                #     print(1)
                #     return False
                # if board[r][c] in hashGrid:
                #     print(2)
                #     return False
                if board[r][c] in hashRow or board[r][c] in hashGrid[(int(r/3), int(c/3))]:
                    print(r, c, board[r][c])
                    print(hashRow, hashGrid)
                    return False
                elif board[r][c] != ".":
                    hashRow.add(board[r][c])
                    hashGrid[(int(r/3), int(c/3))].add(board[r][c])

        # check for col hash
        for c in range(lenCol):
            hashCol = set()
            for r in range(lenRow):
                if board[r][c] in hashCol:
                    return False
                elif board[r][c] != ".":
                    hashCol.add(board[r][c])
        
        return True
            
                

            
