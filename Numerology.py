
#
class Numerology:

    VOWELS = set("aeiou")

    def __init__(self, sNameAB, sDOBAB):
        self.sNameAB = sNameAB
        self.sDOBAB = sDOBAB

        # --- Preprocess DOB once ---
        parts = sDOBAB.replace("/", "-").split("-")
        month = int(parts[0])
        day = int(parts[1])
        digits = sDOBAB.replace("/", "").replace("-", "")

        # --- Precompute values ---
        self.__iLifePathNumber = self.__reduceNumber(sum(int(d) for d in digits))
        self.__iBirthdayNumber = self.__reduceNumber(day)
        self.__iAttitudeNumber = self.__reduceNumber(month + day)

        soul_total = 0
        personality_total = 0

        for ch in sNameAB:
            if ch.isalpha():
                val = self.__letterValue(ch)
                if ch.lower() in self.VOWELS:
                    soul_total += val
                else:
                    personality_total += val

        self.__iSoulNumber = self.__reduceNumber(soul_total)
        self.__iPersonalityNumber = self.__reduceNumber(personality_total)
        self.__iPowerName = self.__reduceNumber(self.__iSoulNumber + self.__iPersonalityNumber)

    # --- Helper Methods ---
    def __reduceNumber(self, iNumber):
        while len(str(iNumber)) > 1:
            iNumber = (iNumber % 10) + (iNumber // 10)
        return iNumber

    def __letterValue(self, ch):
        return ((ord(ch.upper()) - 65) % 9 + 1) if ch.isalpha() else 0

    # --- Getters (Accessors ONLY) ---
    @property
    def lifePath(self):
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
    def powerName(self):
        return self.__iPowerName

    @property
    def Name(self):
        return self.sNameAB

    @property
    def birthDate(self):
        return self.sDOBAB

    def __str__(self):
        return (
            f"\n--- Numerology Outcome ---\n"
            f"Client Name: {self.name:>15}\n"
            f"Client DOB:  {self.birthDate:>15}\n"
            f"Life Path :  {self.lifePath:>15}\n"
            f"Attitude :   {self.attitude:>15}\n"
            f"Birthday :   {self.birthday:>15}\n"
            f"Personality :{self.personality:>15}\n"
            f"Power Name : {self.powerName:>15}\n"
            f"Soul :       {self.soul:>15}"
        )

