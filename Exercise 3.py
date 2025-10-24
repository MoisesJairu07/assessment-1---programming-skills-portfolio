name=input("What is your name ? ") # Ask user for their name and store it in the variable 'name'
hometown=input("What is your hometown ? ") # Ask user for their hometown and store it in the variable 'hometown'

# Start a loop that keeps asking for age until a valid number is entered
while True:
    age=input("How old are you ? ") # Ask user for their age and store it in the variable 'age'
    
    # Check if the input is a valid number (digits only)
    if age.isdigit(): # Convert the string input to an integer and store it in 'age'
        age=int(age) # Exit the loop since we have a valid age
        break
    else:
        print=("Invalid please try again!") # Print error message if input is not a number
        continue
    
# Create a dictionary 'a' to store name, hometown, and age
a={"name":name,
   "hometown":hometown,
   "age":age}

# Print the user's information using the stored variables
print("your name is: ",name, "\nYour Hometown is in: ",hometown, "\nYou are ",age,"years old")
