#min sum of the array is 10 an the maximum sum is 14

def miniMaxSum(l):
    sum = 0
    new = []
    i = 0
    while i < len(l):    
        for j in range(0,len(l)):
            if i != j:
                sum = sum + l[j]
        new.append(sum)
        sum = 0
        i = i + 1
    min = new[0]
    max = new[0]
    for i in range(0,len(new)):
        if max<new[i]:
            max = new[i]
        elif min>new[i]:
            min = new[i]
    print(min,max)
miniMaxSum([1,2,3,4,5])