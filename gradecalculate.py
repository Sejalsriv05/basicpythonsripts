Name=input("ENTER THE NAME OF STUDENT")
marks=int(input("enter the marks"))
def grade(Name,marks):

    if (marks>=90):
         

        return "A"
    if (marks>=80 and marks<90):
        return "B"
    if (marks>=70 and marks<80):
        return "C"
    if (marks>=60 and marks<70):
        return "D"
    if(marks>=50 and marks<60):
        return "E"
result=grade(Name,marks)
print("Student",Name)
print("Grade",result)
