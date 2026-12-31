def minimumNumber(n, password):
    numbers = "0123456789"
    lower_case = "abcdefghijklmnopqrstuvwxyz"
    upper_case = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    special_characters = "!@#$%^&*()-+"
    caps,small,dig,sp = 0,0,0,0
    for i in range(len(password)):
        if password[i] in numbers:
            dig = dig + 1
        elif password[i] in lower_case:
            small = small + 1
        elif password[i] in upper_case:
            caps = caps + 1
        elif password[i] in special_characters:
            sp = sp + 1
    missing = 0
    if caps==0:
        missing = missing+1
    if small==0:
        missing = missing+1
    if dig==0:
        missing = missing+1
    if sp==0:
        missing = missing+1
    if len(password) < 6:
        if (6 - len(password)) > missing:
            return 6 - len(password)
    return missing

print(minimumNumber(3,"ab@aaaa"))