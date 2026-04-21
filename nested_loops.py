# for i in range (2) :
#     for j in range (2):
#         print(f"i :- {i} and j :- {j}")
#     print ()

num = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

for i in num:
    for j in i:
        print(j, end = " ")
        if j == 1 :
            break
    print ()