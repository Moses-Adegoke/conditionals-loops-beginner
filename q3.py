# Question 3 – Grade Checker (use elif) 
# Ask the user for a score (0–100) and print a grade

score = int(input("Enter your score (0–100): "))
if score >= 70 and score <= 100:
    print("Grade: A")
elif score >= 60:
    print("Grade: B")
elif score >= 50:
    print("Grade: C")
elif score >= 40:
    print("Grade: D")
else:
    print("Grade: F")
