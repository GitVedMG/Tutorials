# # functions
# def name(a,b):
#     # print (a+b)
#     return a+b

# #calling 
# add = name(10,20)
# print(add)

# addition = add + 50

# print (add + 10)

def local():
    b = 10
    print(b)

local() 

# print(b) # this will give an error because a is local to the function




# a = "this is global"
def global1(): 
    global a
    a = "this is local"
    print(a)

global1() 

print(a)