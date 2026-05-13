

# Name: Anzhelika Botyan
# Assignment: Planetary Weights Dictionaries
# Reflection: Share what you liked about this assignment?
# I liked being able to work more with dictionaries
# Share what you struggled with?
# I struggled with aligning everything, I tend to code without aligning
# ,and then I get confused with my own code.

# How did you like working with dictionaries and pickling concepts?
# I liked it a lot if I'm being honest, not as hard as I anticipated.
# When you understand the workings behind it, it becomes fun. :)
#
# Share exactly 2 things you learned on this assignment:
# 1. I learned how to set up an "open with" with a file
# 2. I learned how to loop through dictionaries that contained dictionaries

# Import the pickle package
import pickle


# Define a function called main
def main():

    # create a dictionary that contains the planets and their SGF
    dictPlanetWeights = {"Mercury":0.38,
                         "Venus":0.91,
                         "Moon":0.165,
                         "Mars":0.38,
                         "Jupiter":2.34,
                         "Saturn":0.93,
                         "Uranus":0.92,
                         "Neptune":1.12,
                         "Pluto":0.066 }

   # Set up a try/except to see if dictPlanetHistory exists in the file, if not create it ,
    # if exists, open a file and read the dictPlanetHistory from it ,
    try:
        with open("abPlanetaryWeights.db", "rb") as fileAB:
            dictPlanetHistory = pickle.load(fileAB)

    except FileNotFoundError :
        dictPlanetHistory = {}


    # create a While True loop that asks user for Name, if no Name entered
    # ask if you would like to view history, and displays if answer is 'y'
    # if 'n' ask for Name again
    while True:
         sNameAB = input("What is your Name? (enter key to quit): ")

         if sNameAB == "":
             sSeeHistory = input("Would you like to see the history y/n:  ")
             if sSeeHistory.upper() == "Y":

                 for personNameAB, planetWeightsAB in dictPlanetHistory.items():
                     print(f"{personNameAB}, here are your weights on our Solar System\'s planets: ")
                     for planetAB, weightAB in planetWeightsAB.items():
                         if planetAB == "Moon":
                             print(f"{"Weight on our" + " " + planetAB + ":" :<22}{weightAB:>10.2f}")
                         else:
                             print(f"{"Weight on" + " " + planetAB + ':' :<22}{weightAB:>10.2f}")
             continue




     #  Check  if entered Name exists in dictPlanetHistory

         if sNameAB.lower() in (nameAB.lower() for nameAB in dictPlanetHistory):
            print(f"{sNameAB}, is already in the history file. Enter an unique Name.")
            continue

     # A While True loop to ask user to input weight,
     # handle errors if input != number
         while True:
            fUserWeightAB = input("What is your weight: ")
            try:
                fUserWeightAB = float(fUserWeightAB)
                break
            except ValueError:
                print("Weight entered must be a number.")


     # Create a dictionary that contains the calculated users' weights on each planet
         dictPersonWeights = {
            planetAB: weightAB * fUserWeightAB
            for planetAB, weightAB in dictPlanetWeights.items()}

    # Updates history with new Name and weights
         dictPlanetHistory[sNameAB] = dictPersonWeights


    # Print out the Name and Weights of the user
         print(f"{sNameAB}, here are your weights on our Solar System\'s planets: ")
         for planetAB, weightAB in dictPersonWeights.items():
            if planetAB == "Moon":
                print(f"{"Weight on our" + " " + planetAB + ":" :<22}{weightAB:>10.2f}")
            else:
                print(f"{"Weight on" + " " + planetAB + ':' :<22}{weightAB:>10.2f}")

   # Save the updated history dictionary to the file
    with open("abPlanetaryWeights.db", "wb") as file:
            pickle.dump(dictPlanetHistory, fileAB)







main()





