
def staircase(n):
    # Write your code here
    k = n
    ans = ""
    for i in range(n):
        for j in range(k,1,-1):
            ans = ans + " "
        for a in range(0,i+1):
            ans = ans + "#"
        print(ans)
        ans = ""
        k = k - 1
staircase(4)