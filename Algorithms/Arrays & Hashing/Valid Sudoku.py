from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
            seen=set()
            for indexRow in range(9):
                for indexColumn in range(9):
                        if board[indexRow][indexColumn]==".":
                            continue
                        if((indexRow,"row",board[indexRow][indexColumn])) in seen:
                            return False
                        else:
                            seen.add((indexRow,"row",board[indexRow][indexColumn]))
                        if((indexColumn,"col",board[indexRow][indexColumn])) in seen:
                            return False
                        else:
                            seen.add((indexColumn,"col",board[indexRow][indexColumn]))
                        if((indexColumn//3,indexRow//3,board[indexRow][indexColumn])) in seen:
                            return False
                        else:
                            seen.add((indexColumn//3,indexRow//3,board[indexRow][indexColumn]))     
                    
                           
            return True
  
def main():
        board=[["1","2",".",".","3",".",".",".","."],
        ["4",".",".","5",".",".",".",".","."],
        [".","9","1",".",".",".",".",".","3"],
        ["5",".",".",".","6",".",".",".","4"],
        [".",".",".","8",".","3",".",".","5"],
        ["7",".",".",".","2",".",".",".","6"],
        [".",".",".",".",".",".","2",".","."],
        [".",".",".","4","1","9",".",".","8"],
        [".",".",".",".","8",".",".","7","9"]]
        sol=Solution()
        print(sol.isValidSudoku(board))
            
if __name__ == "__main__":
            main()