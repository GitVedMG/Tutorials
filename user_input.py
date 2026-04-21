# 1. Gather inputs
print("--- Character Creator ---")
hero_name = input("Enter your hero's name: ")
hero_power = input("What is their superpower? ")
hero_level = int(input("Enter their starting level (1-10): "))

# 2. Do a quick calculation (to prove the integer conversion worked)
next_level = hero_level + 1

# 3. Output the results using a clean f-string
print("\n--- Character Profile ---")
# old print method seperated by comma or + sign 
# print("Behold", hero_name, "! They have the power of", hero_power, ".")
# print("They are currently level", hero_level, ", but will soon reach level", next_level, "!")

print(f"Behold {hero_name}! They have the power of {hero_power}.")
print(f"They are currently level {hero_level}, but will soon reach level {next_level}!")


# imput = input("Enter your name: ")
#print ("your name is", imput , "thank you")
# print (f"your name is {imput} thank you") 

