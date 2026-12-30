#Apple and oranges

def countApplesAndOranges(s, t, a, b, apples, oranges):
    # Write your code here
    ap = []
    o = []
    for i in range(len(apples)):
        c = a + apples[i]
        ap.append(c)
        c = 0
    for i in range(len(oranges)):
        c = b + oranges[i]
        o.append(c)
        c = 0
    count_a = 0
    count_o = 0
    for i in range(len(ap)):
        if ap[i]>=s and ap[i]<=t:
            count_a = count_a + 1
    for i in range(len(o)):
        if o[i]>=s and o[i]<=t:
            count_o = count_o + 1  
    print(count_a)
    print(count_o)

countApplesAndOranges(7,11,5,15,[-2,2,1],[5,-6])
