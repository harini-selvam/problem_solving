# Given an array of integers, calculate the ratios of its elements that are 
# positive,negative , and zero. Print the decimal value of each fraction on a 
# new line with 6 places after the decimal.



def plusMinus(arr):
    # Write your code here
    length = len(arr)
    neg = 0
    pos = 0
    zero = 0
    for i in range(len(arr)):
        if arr[i] < 0:
            neg = neg + 1
        elif arr[i] > 0:
            pos = pos + 1
        else:
            zero = zero + 1
    print(round(pos/length,6))
    print(round(neg/length,6))
    print(round(zero/length,6))
plusMinus([-4, 3, -9, 0, 4, 1])