#Making a students mark calculator
print("this project is to make a student percentage calculator")
sub_count = int(input("enter number of subject you want to find percentage of"))
sum = 0
for i in range (0,sub_count,1):
    x = int(input("enter the marks out of 100"))
    sum += x
percentage = sum/sub_count
print("the total percentage you attained is" + str(percentage) + "%")
    