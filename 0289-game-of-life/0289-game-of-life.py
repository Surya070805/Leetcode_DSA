class Solution(object):


    
    def count_neighbour(self,board,r,c):
        rows, col=len(board),len(board[0])
        nei=0
        for i in range(r-1,r+2):
            for j in range(c-1,c+2):
                if ((i==r and j==c) or i<0 or j<0 or i==rows or j==col):
                    continue
                if board[i][j] in [1,3]:
                    nei+=1
        return nei    

    def gameOfLife(self, board):
        """
        :type board: List[List[int]]
        :rtype: None Do not return anything, modify board in-place instead.

        OLD  NEW  VAL
        0     0   0
        1     1   1
        0     1   2
        1     0   3

        1   <2      0
        1   (2,3)   1
        1   >3      0
        0   3       1

        """
        rows, col=len(board),len(board[0])

        for i in range(rows):
            for j in range(col):
                nei= self.count_neighbour(board,i,j)
                if board[i][j] in [1,3]:
                    if nei <2 or nei >3:
                        board[i][j]=3
                    elif nei in [2,3]:
                        board[i][j]=1
                else:
                    if nei==3:
                        board[i][j]=2

        for i in range(rows):
            for j in range(col):
                if board[i][j] in [1,2]:
                    board[i][j]=1
                else:
                    board[i][j]=0



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna