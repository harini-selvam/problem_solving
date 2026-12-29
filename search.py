#search

def introTutorial(V, arr):
    # Write your code here
    for i in range(0,len(arr)):
        if V == arr[i]:
            return i
print(introTutorial(4,[1, 4, 5, 7, 9, 12]))