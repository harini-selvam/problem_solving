# The median of a list of numbers is essentially its middle element after sorting. The same number of elements occur after
# it as before. Given a list of numbers with an odd number of elements, find the median?


def findMedian(arr):
    # Write your code here
    for i in range(0,len(arr)-1):
        for j in range(len(arr)-1):
            if arr[j]>arr[j+1]:
                t = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = t
    median = len(arr)//2
    return arr(median)
print(findMedian([0,1,2,4,6,5,3]))