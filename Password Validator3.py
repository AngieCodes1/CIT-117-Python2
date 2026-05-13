# Name: Anzhelika Botyan
# Assignment: Password Validator
# Reflection: Share what you liked about this assignment?
# I liked creating a dictionary and splitting the Full Name
# I didn't quite understand it before but, now I do :)
# Share what you struggled with?
# I struggled with getting the syntax to work the way I wanted it to
# The logic wouldn't come together in my head for a while, I kept refining it

# How did you write your code to be efficient and reduce redundancy?
# I set a 'for' loop, that ran most of my checks through each character once
# instead of running each check through the password multiple times.
#
# Share exactly 2 things you learned on this assignment:
# 1. I learned how to set up and use a dictionary
# 2. I learned how to set flags


#Main function that calls both the Name Function and Password Function
def main():
    sNameAB = full_name()
    valid_password(sNameAB)


# Function that prompts the user for input of fullname, and returns input
def full_name():
        sNameAB = input('Enter full Name such as John Smith:  ')
        return sNameAB




#Function for performing validity checks and outputting error messages
def valid_password(sNameAB):

# Create a list that contains special characters
    special_char = ['!', '@', '#', '$', '%', '^']
# Call the Initials function to extract initials
    sInitialsAB = get_initials(sNameAB)

# Set a While True loop to keep asking for input until condition is met
# and breaks out

    while True:
        #Prompt user for a password
        sPasswordAB = input('Enter a new Password: ')
        #Call the repeating character function to check for repeating characters
        counting_repeating_char = check_for_repeating_char(sPasswordAB)
        #Set flags
        ContainsCorrectLengthAB = False
        NoPassAB = True
        NoInitialsAB = True
        ContainsUpperCaseAB = False
        ContainsLowerCaseAB = False
        ContainsDigitAB = False
        ContainsSpecialCharAB = False
        NoRepeatsAB = True
        # Create a list for collecting repeating characters
        Repeating_charsAB = []

        # Check if conditions are met for length, initials, and containing "pass"
        if len(sPasswordAB) in range(8, 13): ContainsCorrectLengthAB = True

        if sPasswordAB.lower().startswith('pass'): NoPassAB = False
        if sInitialsAB.lower() in sPasswordAB.lower(): NoInitialsAB = False

        # A For Loop for checking if each character has an upper,lower, digit,
        # or special character
        for character in sPasswordAB:
            if character.isupper() :
                ContainsUpperCaseAB = True
            if character.islower():
                ContainsLowerCaseAB = True
            if character.isdigit():
                ContainsDigitAB = True
            if character in special_char :
                ContainsSpecialCharAB = True
        # Check every character in the password.
        # If any character appears more than once, mark the password as False
        # and repeated characters to list.
        for repeat_char, count in counting_repeating_char.items():
            if count > 1:
                NoRepeatsAB = False
                Repeating_charsAB.append((repeat_char, count))
     # Compare Flags, print error message if comparison failed
        if not ContainsCorrectLengthAB:
            print('Password must be between 8 and 12 characters')
        if not NoPassAB:
            print('Password can\'t start with "Pass"')
        if not ContainsUpperCaseAB:
            print('Password must contain at least 1 uppercase character')
        if not ContainsLowerCaseAB:
            print('Password must contain at least 1 lowercase character')
        if not ContainsDigitAB:
            print('Password must contain at least 1 digit')
        if not ContainsSpecialCharAB:
            print('Password must contain at least 1 of these special characters: ! @ # $ % ^')
        if not NoInitialsAB:
            print("Password must not contain user initials.")
        if not NoRepeatsAB:
            print("Cannot contain repeating characters")
            print("These characters appear more than once:")
            # Print the repeating characters that accumulated in Repeating List
            for char, count in Repeating_charsAB:
                print(f"{char}: {count} times")

        #Test if all Flags == True , if yes, print success message and break
        #out of loop, else, print error message and continue asking for password

        ValidPassword = ContainsCorrectLengthAB and NoPassAB and NoInitialsAB and\
                         ContainsUpperCaseAB and ContainsLowerCaseAB and \
                         ContainsDigitAB and ContainsSpecialCharAB and NoRepeatsAB
        if ValidPassword:
            print('~~~~ ✨Password is valid and OK to use ✨~~~')
            break
        else:
            print('Password is not valid')


# Create a function that creates a dictionary,
# A for loop to loop through each character,
# Create key, value pairs,
# if character appears more than once, update count, if not , set to 1
# return dictionary
def check_for_repeating_char(sPasswordAB):
    characterDict = {}
    for char in sPasswordAB.lower():
        if char in characterDict:
            characterDict[char] += 1
        else:
            characterDict[char] = 1
    return characterDict


# Create a function to extract initials from parameter, Full Name.
# Return the initials
def get_initials(sNameAB):
    split_name = sNameAB.split()
    sInitialsAB = split_name[0][0] + split_name[1][0]
    return sInitialsAB



main()

