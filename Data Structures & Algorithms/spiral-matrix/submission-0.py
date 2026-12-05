class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        direct=((0,1),(1,0),(0,-1),(-1,0))
        visited=set()
        rows,cols=len(matrix),len(matrix[0])
        i,j=0,0
        res=[]
        curr=0
        visited.add((i,j))
        res.append(matrix[i][j])
        x=0
        while len(visited)<rows*cols:

            while 0<=i+direct[curr][0]<rows and 0<=j+direct[curr][1]<cols and (i+direct[curr][0],j+direct[curr][1]) not in visited:
                i+=direct[curr][0]
                j+=direct[curr][1]
                visited.add((i,j))
                res.append(matrix[i][j])
            curr=(curr+1)%4
        return res
