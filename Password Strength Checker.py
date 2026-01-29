def Password_Strength_Checker(password):

    feedback = []

    points = 0

    if len(password) >= 8:
        points += 1
    else:    
        feedback.append("password must be atleast of 8 characters.")

    if  any(i.isupper() for i in password):
        points +=1
    else:
        feedback.append("Add uppercase letters for a strong password.")

    if any(i.islower() for i in password):
        points +=1
    else:
        feedback.append("Add lowercase letters for a strong password.")

    if any(i.isdigit() for i in password):
        points += 1    
    else:
        feedback.append("Add digits for a strong password.") 

    if any(not i.isalnum() for i in password):       
        points += 1
    else:
        feedback.append("Add special characters ($,#, &, %,etc)")

    return points , feedback

def strength_of_pass(points):

    if points <= 2:
        return "Weak password ❌"   

    elif points == 3 or points == 4:
        return "Medium level password 🙂" 

    else:
        return "Strong password 🎯"


if __name__ == "__main__" :   

    import getpass

    password = getpass.getpass("Enter your password: ")
    print("Password received!")

    points , feedback = Password_Strength_Checker(password)
    strength = strength_of_pass(points)

    print("\nPassword Strength:", strength)
    print("Points:", points, "/ 5")

    if feedback:
        print("\nFeedback to improve:")
        for j in feedback:
            print("-", j)