# lopps (for loop) , range () 3 parameters (start, stop, step)
# for i in range (10,0,-1):
    # i += 12
    # print (i) # it will print 1,3,5,7,9

# for i in range (5):
#     inp = input("enter your password :")
#     if inp == "1234":
#         print ("welcome")
#         break
#     else :
#         print ("incorrect password")
#         print (f"you have {4-i} attempts left")
# else :
#     print ("you have used all your attempts")









# password matching system

for i in range(5) : # initializing the loop
    # taking user input
    inp = input("enter your password : ")
    # pre defined password
    passwd = "1234"
    if inp == passwd : # login logic
        print ("welcome to the bank")
        break # breaking if true
    else : # retrying 
        print ("wrong password try again")
        print (f"you can attaimpt {4-i} ramaining")
else : # after 24 hours logic
    print ("you have exceeded your limit wait for 24 hours")