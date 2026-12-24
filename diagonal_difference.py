#Diagonal difference

def diagonalDifference(arr):
    # Write your code here
    l = 0
    r = 0
    for i in range(0,len(arr)):
        for j in range(len(arr[i])):
            
            if i == j:
                l = l + arr[i][j]
   
    k = 0
    for i in range(len(arr)-1,-1,-1):
        for j in range(k,k+1):
            r = r + arr[j][i]
        k = k + 1
    if l>r:       
        diagonal = l - r
    else:
        diagonal = r - l
    return diagonal

arr = [[1,2,3],[4,5,6],[9,8,9]]
print(diagonalDifference(arr))