#Name : Anzhelika Botyan
# Assignment: Numerology Classes
# Reflection: Share What you liked about this assignment?
#
# I liked using what we learned in class in a real program( using Classes)
# I also enjoyed using the @property method to simplify how values are accessed
#
#Share what you struggled with:
#
# I struggled with getting my logic to work the way I intended it to, little bugs
# here and there that kept messing up my code, for example I changed something and
# that completely broke my logic
#
# I think that we could've used a Class for the Password Validator project
# Instead of checking if the password met certain requirements using a loop
# we could create a class that has the requirements coded in and all we had to was pass in a password
#
# Share 2 things you learned in this assignment
# 1) I learned how to use the @property method
# 2) I learned how to structure a class and use it in a program

 # Import Class and modules that help with date validation
import re
from datetime import datetime
import NumerologyLifePathDetails


# Create object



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
    sNumClientAB= NumerologyLifePathDetails.Numerology(sFullNameAB, sDOBAB)

   # Output the formatted numerology results using the class's __str__ method

    print(sNumClientAB)
    

main()
















