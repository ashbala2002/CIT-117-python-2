# Name: Ashbala Khan
# Assignment: Numerology Inheritance
# Code Name: Numerologyinheritance

# Reflection:
# I liked storing the calculations in private variables because it made the program more efficient.
# I struggled with understanding how private variables and properties work together.
# Decorators allow programmers to add functionality to methods while keeping the code cleaner.
# 1. I learned how inheritance allows a child class to reuse parent class code.
# 2. I learned how properties and private variables help organize and protect data.

# Parent class
class Numerology:

    # Constant used to check vowels
    VOWELSAK = "AEIOU"

    # Constructor runs automatically when the object is created
    def __init__(self, sNameak, sDOBak):

        # Store the name and DOB in private variables
        self.__sNameak = sNameak.upper()
        self.__sDOBak = sDOBak

        # Split DOB once so we do not repeat this in every method
        self.__sMonthak, self.__sDayak, self.__sYearak = self.__sDOBak.split("/")

        # Calculate and store all date numbers one time
        self.__iLifePathNumberak = self.__calculateLifePath()
        self.__iAttitudeNumberak = self.__calculateAttitude()
        self.__iBirthdayNumberak = self.__reduceNumber(int(self.__sDayak))

        # Start name number totals at 0
        self.__iSoulNumberak = 0
        self.__iPersonalityNumberak = 0
        self.__iPowerNameak = 0

        # Process the name one time
        self.__processName()

        # Reduce final name totals to single digits
        self.__iSoulNumberak = self.__reduceNumber(self.__iSoulNumberak)
        self.__iPersonalityNumberak = self.__reduceNumber(self.__iPersonalityNumberak)
        self.__iPowerNameak = self.__reduceNumber(self.__iPowerNameak)

    # Private method to reduce a number to one digit
    def __reduceNumber(self, iValueak):

        while iValueak > 9:

            iSumak = 0

            # Add each digit together
            for sDigitak in str(iValueak):
                iSumak += int(sDigitak)

            iValueak = iSumak

        return iValueak

    # Private method to calculate Life Path number
    def __calculateLifePath(self):

        iTotalak = 0

        # Add every digit from the DOB
        for sCharacterak in self.__sDOBak:
            if sCharacterak.isdigit():
                iTotalak += int(sCharacterak)

        return self.__reduceNumber(iTotalak)

    # Private method to calculate Attitude number
    def __calculateAttitude(self):

        iTotalak = 0

        # Attitude uses month and day only
        for sCharacterak in self.__sMonthak + self.__sDayak:
            iTotalak += int(sCharacterak)

        return self.__reduceNumber(iTotalak)

    # Private method to process name letters one time
    def __processName(self):

        for sCharacterak in self.__sNameak:

            # Skip spaces, hyphens, and symbols
            if sCharacterak.isalpha():

                # Convert letter to numerology value
                iCharacterValueak = ((ord(sCharacterak) - 65) % 9) + 1

                # Power Name uses all letters
                self.__iPowerNameak += iCharacterValueak

                # Soul uses vowels
                if sCharacterak in Numerology.VOWELSAK:
                    self.__iSoulNumberak += iCharacterValueak

                # Personality uses consonants
                else:
                    self.__iPersonalityNumberak += iCharacterValueak

    # PROPERTIES

    @property
    def Name(self):
        return self.__sNameak

    @property
    def Birthdate(self):
        return self.__sDOBak

    @property
    def LifePath(self):
        return self.__iLifePathNumberak

    @property
    def Attitude(self):
        return self.__iAttitudeNumberak

    @property
    def BirthDay(self):
        return self.__iBirthdayNumberak

    @property
    def Soul(self):
        return self.__iSoulNumberak

    @property
    def Personality(self):
        return self.__iPersonalityNumberak

    @property
    def PowerName(self):
        return self.__iPowerNameak


# Child class inherits from Numerology
class NumerologyLifePathDetails(Numerology):

    # Dictionary stores descriptions for each Life Path
    LIFE_PATH_DESCRIPTIONS_AK = {

        1: "The Independent: Wants to work and think for themselves",

        2: "The Mediator: Avoids conflict and wants love and harmony",

        3: "The Performer: Likes music, art and to perform or get attention",

        4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",

        5: "The Adventurer: Likes to travel and meet others, often an extrovert",

        6: "The Inner Child: Is meant to be a parent and one that is young at heart",

        7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",

        8: "The Executive: Gravitates to money and power",

        9: "The Humanitarian: Helps others and learns the hard way"
    }

    # Constructor for child class
    def __init__(self, sNameak, sDOBak):

        # Call parent constructor
        super().__init__(sNameak, sDOBak)

    # Property returns Life Path description
    @property
    def LifePathDescription(self):

        return NumerologyLifePathDetails.LIFE_PATH_DESCRIPTIONS_AK[self.LifePath]