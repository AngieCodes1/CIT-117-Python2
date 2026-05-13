# Create a class to calculate numerology values based on a person's name and birthdate
class Numerology:

    # Set of vowels used to separate "soul" and "personality" calculations
    VOWELS = set("aeiou")

    # Constructor method, runs when a new Numerology object is created, takes name and dob as parameters
    def __init__(self, sNameAB, sDOBAB):

        # Store name and date of birth as object attributes
        self.sNameAB = sNameAB
        self.sDOBAB = sDOBAB

        # Preprocess date of birth
        # Replace "/" with "-" so we can split the date more easily
        partsAB = sDOBAB.replace("/", "-").split("-")

        # Extract month and day as integers
        monthAB = int(partsAB[0])
        dayAB = int(partsAB[1])

        # Remove slashes and dashes to get only digits from DOB
        digitsAB = sDOBAB.replace("/", "").replace("-", "")

        # alculate Life Path Number
        # Add all digits in the birthdate, then reduce to a single digit
        self.__iLifePathNumber = self.__reduceNumber(sum(int(d) for d in digitsAB))

        # Birthday number is just the reduced day of birth
        self.__iBirthdayNumber = self.__reduceNumber(dayAB)

        # Attitude number is month + day, then reduced
        self.__iAttitudeNumber = self.__reduceNumber(monthAB + dayAB)

        # Variables to hold name based calculations
        soul_totalAB = 0
        personality_totalAB = 0

        # Loop through each character in the name
        for ch in sNameAB:

            # Only process letters (ignore spaces or symbols)
            if ch.isalpha():

                # Get numeric value of the letter
                val = self.__letterValue(ch)

                # Vowels contribute to Soul Number
                if ch.lower() in self.VOWELS:
                    soul_totalAB += val

                # Consonants contribute to Personality Number
                else:
                    personality_totalAB += val

        # Reduce totals into final numerology numbers
        self.__iSoulNumber = self.__reduceNumber(soul_totalAB)
        self.__iPersonalityNumber = self.__reduceNumber(personality_totalAB)

        # Power Name is combination of Soul + Personality numbers
        self.__iPowerName = self.__reduceNumber(
            self.__iSoulNumber + self.__iPersonalityNumber)

    # Private Helper method, reduces a number to a single digit
    def __reduceNumber(self, iNumber):

        # Keep reducing until only one digit remains
        while len(str(iNumber)) > 1:
            iNumber = (iNumber % 10) + (iNumber // 10)

        return iNumber

    # Private Helper method,  converts a letter into a number
    def __letterValue(self, ch):

        # Process alphabet characters
        return ((ord(ch.upper()) - 65) % 9 + 1) if ch.isalpha() else 0

    # Getter methods (used to access private values safely), using the @property decorator

    @property
    def LifePath(self):
        return self.__iLifePathNumber

    @property
    def BirthDay(self):
        return self.__iBirthdayNumber

    @property
    def Attitude(self):
        return self.__iAttitudeNumber

    @property
    def soul(self):
        return self.__iSoulNumber

    @property
    def Personality(self):
        return self.__iPersonalityNumber

    @property
    def PowerName(self):
        return self.__iPowerName

    @property
    def Name(self):
        return self.sNameAB

    @property
    def BirthDate(self):
        return self.sDOBAB

    # String representation of the object (what prints when you use print())
    def __str__(self):
        return (
            f"\n--- Numerology Outcome ---\n"
            f"Client Name: {self.Name:>15}\n"
            f"Client DOB:  {self.BirthDate:>15}\n"
            f"Life Path :  {self.LifePath:>15}\n"
            f"Attitude :   {self.Attitude:>15}\n"
            f"Birthday :   {self.BirthDay:>15}\n"
            f"Personality :{self.Personality:>15}\n"
            f"Power Name : {self.PowerName:>15}\n"
            f"Soul :       {self.soul:>15}"
        )


# Child class that extends Numerology with additional life path descriptions
class NumerologyLifePathDetails(Numerology):

    # Constructor: calls parent class constructor
    def __init__(self, sNameAB, sDOBAB):
        Numerology.__init__(self, sNameAB, sDOBAB)

    # Returns a description based on the Life Path number
    @property
    def LifePathDescription(self):

        # Dictionary mapping each life path number to a meaning
        dLifePathDescriptionsAB = {

            1: "The Independent: Wants to work/think for themselves",
            2: "The Mediator: Avoids conflict and wants love and harmony",
            3: "The Performer: Likes music, art and to perform or get attention",
            4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
            5: "The Adventurer: Likes to travel and meet others, often an extrovert",
            6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
            7: "The Naturalist: Enjoys nature and water and alternative life paths, open to spirituality",
            8: "The Executive: Gravitates to money and power",
            9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
        }

        # Return description for the current Life Path number
        return dLifePathDescriptionsAB.get(self.LifePath)

    # __str__ to include Life Path description
    def __str__(self):
        return (Numerology.__str__(self)+ f"\nLife Path Description: {self.LifePathDescription}")