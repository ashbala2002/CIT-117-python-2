# Name: Ashbala Khan
# Assignment: Numerology
class Numerology:

    # Constant for vowels
    VOWELS = "AEIOU"

    # Constructor 
    def __init__(self, sNameak, sDOBak):
        # Store name in uppercase for consistency
        self.sNameak = sNameak.upper()

        # Store date of birth
        self.sDOBak = sDOBak
    # This method reduces any number to a single digit
    def _reduceNumber(self, iValueak):

        # Keep reducing until number is one digit
        while iValueak > 9:

            iSumak = 0 

            # Loop through each digit in the number
            for sDigitak in str(iValueak):
                iSumak += int(sDigitak)

            # Update value with new sum
            iValueak = iSumak

        return iValueak
    # Converts letter to number
    def _getLetterValue(self, sLetterak):
        return ord(sLetterak) - 64
    # This method calculates total for name-based values
    # It is reused by Soul, Personality, and Power Name
    def _getNameTotal(self, bUseVowelsak=None):

        iTotalak = 0

        # Loop through each character in name
        for sCharak in self.sNameak:

            # Skip anything that is not a letter
            if not sCharak.isalpha():
                continue

            # If we only want vowels
            if bUseVowelsak is True and sCharak not in Numerology.VOWELS:
                continue

            # If we only want consonants
            if bUseVowelsak is False and sCharak in Numerology.VOWELS:
                continue

            # Add letter value to total
            iTotalak += self._getLetterValue(sCharak)

        # Reduce final result to single digit
        return self._reduceNumber(iTotalak)
    # Returns name
    def getName(self):
        return self.sNameak

    # Returns birthdate
    def getBirthdate(self):
        return self.sDOBak

    # LIFE PATH NUMBER
    # Add ALL digits of DOB
    def getLifePath(self):

        iTotalak = 0

        # Loop through each character in DOB
        for sCharak in self.sDOBak:
            if sCharak.isdigit():
                iTotalak += int(sCharak)

        return self._reduceNumber(iTotalak)

    # ATTITUDE NUMBER
    # Add digits from month + day only
    def getAttitude(self):

        # Split DOB into month, day, year
        sMonthak, sDayak, sYearak = self.sDOBak.split("/")

        iTotalak = 0

        # Add digits of month
        for sCharak in sMonthak:
            iTotalak += int(sCharak)

        # Add digits of day
        for sCharak in sDayak:
            iTotalak += int(sCharak)

        return self._reduceNumber(iTotalak)

    # BIRTHDAY NUMBER
    # Use only day part
    def getBirthDay(self):

        sMonthak, sDayak, sYearak = self.sDOBak.split("/")

        iDayak = int(sDayak)

        return self._reduceNumber(iDayak)

    # PERSONALITY NUMBER (consonants)
    def getPersonality(self):
        return self._getNameTotal(False)

    # POWER NAME NUMBER (all letters)
    def getPowerName(self):
        return self._getNameTotal()

    # SOUL NUMBER (vowels)
    def getSoul(self):
        return self._getNameTotal(True)