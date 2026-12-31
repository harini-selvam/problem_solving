# camelcase count how many words are concatenated

def camelcase(s):
    # Write your code here
    c = 1
    for i in range(0,len(s)):
        if s[i].isupper():
            c = c + 1
    return c
print(camelcase("saveTimeForFuture"))