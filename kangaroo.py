def kangaroo(x1, v1, x2, v2):
    # Write your code here
    ans = "NO"
    while True:
        if x1 == x2:
            ans = "YES"
            break
        if (x1 > x2 and v1 >= v2) or (x2 > x1 and v2 >= v1):
            break
        x1 = x1 + v1
        x2 = x2 + v2
    return ans
print(kangaroo(0,2,5,3))