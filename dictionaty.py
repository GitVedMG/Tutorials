# dictionary 
dictionary  = {
    "student0" :{
        "name" : "anika",
        "address" : "banglore",
        "phno" : 123458952,
    },
    "student" :{
        "name" : "ankit",
        "address" : "delhi",
        "phno" : 1234567890,
    }
}

# extract = dictionary.items()
# print(dictionary)

# for value in dictionary.values():
#     print(value)

for key,value in dictionary.items():
    print(f" this is main key {key}")
    for key1,value1 in value.items():
        print(f"key {key1} value {value1}")