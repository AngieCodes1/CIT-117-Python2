# Name : Anzhelika Botyan
# Assignment: Numerology Inheritance
# Reflection: Share What you liked about this assignment?
#
# I liked implementing what we built in class (bank account/savings account) into another project.
# I really enjoyed using the @property method and seeing inheritance in action
#
# Share what you struggled with:
#
# Nothing much really, I changed up my code so that all the computing logic is in the __init__
# for better efficiency
# the videos/examples  you provided covered everything
#
# Decorations help coders write clean code and make programs easier to understand.
# They modify how a function or method behave without rewriting the code, they ley method behave like variables
# This way the process of how values are accessed are simplified

# Share 2 things you learned in this assignment
# 1) I learned how to use the @property method
# 2) I learned how to work with inheritance, creating a parent class and a child class.

# Import Class and modules that help with date validation
import re
from datetime import datetime
import NumerologyLifePathDetails






# Create a function for checking if birthdate entered matches format
def isValidDateFormat(sDateToTest: str) -> bool:
    return bool(re.match(r'^\d{2}[-/]\d{2}[-/]\d{4}$', sDateToTest))


# Create a function that checks that the  birthdate entered is a real calendar date
def isValidDate(sDateToTest: str) -> bool:
    sDateToTest = sDateToTest.replace("/", "").replace("-", "")
    try:

        datetime.strptime(sDateToTest, '%m%d%Y')
        return True
    except:
        return False


# Main function that prompts user for birthdate and full Name, validates entries
# Repeats until both Name and birthdate entered are valid
def main():
    while True:
        sFullNameAB = input("Enter a full Name such as John Smith: ").strip()
        if not sFullNameAB:
            print("Please enter a valid full Name")
            continue

        sDOBAB = input("Enter birthdate such as 04/22/2026: ").strip()
        if not sDOBAB:
            print("Please enter a valid birthdate")
            continue

        if not isValidDateFormat(sDOBAB) or not isValidDate(sDOBAB):
            print("Please enter a valid birthdate")
            continue

        break

    # Create a Numerology object using the user's Name and birthdate
    # This object will compute and store all numerology values
    objNumerologyAB = NumerologyLifePathDetails.NumerologyLifePathDetails( sFullNameAB,sDOBAB)
    # Output results
    print(objNumerologyAB)





main()

