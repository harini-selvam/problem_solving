def pangrams(s):
    # Write your code here
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    caps = s.lower()
    c = 0
    for i in range(len(alphabet)):
        if alphabet[i] in caps:
            c = c + 1
    if c == 26:
        return "pangram"
    else:
        return "not pangram"
print(pangrams("We promptly judged antique ivory buckles for the prize"))