import json

file_name = "crud.json"
#w = write, r = read, x = execute 
data = {
    "name" : "kushagra", 
    "age": 30,
    "country" : "india"
}
try: 
    with open(file_name, "w") as file :
        json.dump(data, file, indent= 4)
        print(f"data successfully written to {file_name}")
except Exception as e :
    print(e)