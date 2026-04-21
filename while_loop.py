# while loop 
# in for loop case range (start , stop , step)

# i = 0 # Start at 0
# while True :
#     i += 1 # Increment at the top
#     if i == 11:
#         continue # Skips printing 11, but i is already 12 for the next loop
#     print(i)
#     if i == 20 :
#         break

# i = 1
# while i<= 5:
#     print("*" *i)
#     i+= 1


# i = 18
# if i == 18 :
#     pass
# else :
#     print ("hello")

# i = 1 
# while i <= 9 :
#     i+= 1
#     for j in range (1, i):
#         print (f"i:-{i} j:-{j}", end = "\n") 
    # print ()

# arr = [10,20,30,40,50]
# arr1 = ["name1","name2","name3","name4","name5"]
# for a in enumerate(arr): 
#     print(a)

# for i , j in zip(arr,arr1):
#     print(f"marks is {i} of the student {j}") 


# --- Merged Example (Conceptual Merge of while, enumerate, and zip) ---
print("\n--- Merged Demonstration ---")
arr = [10, 20, 30, 40, 50]
arr1 = ["name1", "name2", "name3", "name4", "name5"]

counter = 0
while counter < 1:  # while loop logic (Snippet 1)
    # Combining enumerate (Snippet 2) and zip (Snippet 3)
    for rank, (mark, name) in enumerate(zip(arr, arr1), start=1):
        print(f"Rank {rank}: Student {name} has marks {mark}")
        
        # Nested loop logic (carrying over the pattern concept from Snippet 1)
        for detail in range(1, 2):
            print(f"   -> Processing status for {name}: Success")
    counter += 1