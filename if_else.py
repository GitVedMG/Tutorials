# age = input("enter your age : ")
# integer = int(age) 
# if integer >= 18 and integer < 25:
#     print("you are above 18")
# elif integer >=25 :
#     print("you are above 25")
# else :
#     print ("you are below 18")

# simple if : 
# a = 20 
# if a >10 : 
#     print("a is greater than 10")
# else :
#     print("a is less than 10") 

# elif ladder : 
# if a > 10 :
#     print("a is greater than 10")
# elif a > 20 :
#     print("a is greater than 20")
# else :
#     print("a is less than 10") 


# nested if 
# a = input ("enter password : ")
# if a == "1234": 
#     print ("welcome")
#     b = input ("enter your name : ")
#     if b == "mishra":
#         print  ("you are admin")
#     else : 
#         print ("get out you are not admin")
# else : 
#     print ("wrong password")


# Q : there is teacher you have to verify that if she is a teacher using a teacher password if the password is corect then she can enter the student name and 5 subject marks and then the program will calculate the average percentage of the student and print reasult. that program should have a prevention or feature for student

# taking the role input 
role = input("enter your role : ")
if role == "teacher" or role == "Teacher" or role == "TEACHER" :
    password = input("enter your password : ")
    if password == "1234":
        name = input("enter student name : ")
        t_sub_1 = int(input("enter first subject number :" )) # taking first subject input
        t_sub_2 = int(input("enter second subject number :" ))
        t_sub_3 = int(input("enter third subject number :" ))
        t_sub_4 = int(input("enter fourth subject number :" ))
        t_sub_5 = int(input("enter fifth subject number :" ))
        t_total = t_sub_1 + t_sub_2 + t_sub_3 + t_sub_4 + t_sub_5 
        t_average = t_total / 5 
        print (f" {name} average percentage is {t_average}")
    else :
        print ("incorrect password")
elif role == "abc" :
    print ("you are not a teacher neither student")

# this is else block designed to ask question from student
# this will get triggered at any wrong input except abc
else : 
    # askin the user if he wants to check his reasult 
    # assuming he is student 
    print ("you are a student")
    print ("do you want to check reasult :") 
    yes_no = input ("enter y/n to start checking ")
    if yes_no == "y" :
        sub_1 = int(input("enter first subject number :" ))
        sub_2 = int(input("enter second subject number :" ))
        sub_3 = int(input("enter third subject number :" ))
        sub_4 = int(input("enter fourth subject number :" ))
        sub_5 = int(input("enter fifth subject number :" ))
        total = sub_1 + sub_2 + sub_3 + sub_4 + sub_5 
        average = total / 5 
        print (f"your total percentage is {average}")
    else : 
        print ("its ok!")

# passwd = input (write your password)