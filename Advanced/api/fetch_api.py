import requests
url = "http://localhost:7000/user/data"

responce = requests.get(url)

if responce.status_code == 200 :
    data = responce.json()
    # print(data)
    for row in data :
        print (f" name is {row['name']}, age is {row['age']}, country is {row['country']}")
        if row['name'] == "kushagra" :
            break
else : 
    print("failed ")
