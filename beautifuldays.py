def beautifulDays(i, j, k):
    # Write your code here
    count = 0
    while i<=j:
        t = i
        ans = 0
        while t > 0:
            mod = t % 10
            ans = (ans * 10) + mod
            t = t // 10

        res = (abs(i-ans)) / k
        if res == int(res):
            count = count + 1
        # a,b = 0,0
        i = i + 1
    return count
print(beautifulDays(13,45,3))