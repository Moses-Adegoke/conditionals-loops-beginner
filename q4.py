# Question 4 – Password Prompt Ask the user to input a password. 
# Keep asking until they enter the correct password (python123).
 
correct_password = "python123" 
password = input("Enter the password: ") 
while password != "python123": 
    print("Wrong password, try again") 
print("Password accepted!")


