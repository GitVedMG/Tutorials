# a = 20 , 30 , 40 , 50
# print (a)
# print (type(a))
a = [
    [10,20,30],
    [40,50,60],
    [70,80,90]
]
# print (enumerate(a, start = 1)) 
for i in enumerate(a):
    print(i)
# print (a[0][1])  
# print(type(a))
# a.append(50)
# print(a)
# a.insert(2,15)
# print(a) 

# for i in a :
#     for j in i : 
#         print(j, end = " ")
#     print ()

#zip function 
num = [10,20,30,40,50]
name = ["name1","name2","name3","name4","name5"]
for i in zip(num,name):
    print(f"marks is {i[0]} of the student {i[1]}")