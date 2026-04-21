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

# delete

# with open(file_name, "w") as file :
#     pass
# it will be automatically delete everything

# update 

with open(file_name, "r") as file :
    current_data = json.load(file)
    print("Before update:", current_data)

# Update the specific field in the dictionary
current_data["name"] = "mishra"

# Write the entire updated dictionary back to the file
with open(file_name, "w") as file :
    json.dump(current_data, file, indent = 4)


print("updated successfully")

with open(file_name, "r") as file :
    updated_data = json.load(file)
    print("After update:", updated_data)
