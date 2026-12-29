# If the difference between the grade and the next multiple of 5 is less than 3, round grade up to the next multiple of 5.
# If the value of grade is less than 38, no rounding occurs as the result will still be a failing grade.

def gradingStudents(grades):
    # Write your code here
    new = []
    for i in range(len(grades)):
        if grades[i] <38:
            new.append(grades[i])
        else:
            val = (((grades[i]//5)+1)*5)
            dif = val - grades[i] 
            if dif < 3:
                new.append(val)
            else:
                new.append(grades[i])
    return new

print(gradingStudents([73,67,38,33]))