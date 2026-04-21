# rwx, r =read , w = write, x = execute 

import json

file_name = "details.json"

# data = [
#     {
#     "name" : "Kushagra",
#     "age" : 30,
#     "country" : "india"
# },
#     {
#     "name" : "mishra",
#     "age" : 20,
#     "country" : "india"
# },
#     {
#     "name" : "ankit",
#     "age" : 32,
#     "country" : "america"
# },
# ]

# try :
#     with open(file_name, "w") as file :
#         json.dump(data, file, indent=4)
#         print (f" data written successfully {file_name}")
    
# except Exception as e :
#     print(e)

#read
# try : 
#     with open(file_name, "r") as file :
#         current_data = json.load(file)
#         print(current_data)


# except Exception as e:
#     print(e)
# delte
# try :
#     with open(file_name, "w") as file :
#         pass
# except Exception as e :
#     print(e)

# #read
# try : 
#     with open(file_name, "r") as file :
#         current_data = json.load(file)
#         print(current_data)
# except Exception as e :
#     print(e)

# update 

with open(file_name, "r") as file :
    current_data = json.load(file)
    print("Before update:", current_data)

if isinstance(current_data, list):
    current_data[1]["name"] = "yash"

try :
    with open(file_name, "w") as file :
        json.dump(current_data, file, indent=4)
except Exception as e :
    print(e)