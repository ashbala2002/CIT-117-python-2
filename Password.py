# Ashbala KHan
# Password Validation
# Questions
#1: I liked that this assignment made me think logically. Each rule had to be checked carefully. I liked the program because
# I used the functions, strings and loops all in one program.
#2: The hardest part for me was the repeating characters and making sure they only print once.
#3:I reduced redundancy by writing one loop to check all character conditions instead of repeating code.
#4: I learned how password validation works and how to apply string functions in practical scenarios.
while True:

    sInitialsAK = "ak"
    # Asking user to enter password
    sPassAK = input("Enter password: ")

    bValidAK = True

    # String checks
    # Checking password length
    if len(sPassAK) < 8 or len(sPassAK) > 12:
        print("Password must be between 8 and 12 characters")
        bValidAK = False
# Checking password starting with "pass"
    if sPassAK.lower().startswith("pass"):
        print("Password can't start with Pass.")
        bValidAK = False
# Checking password does not have user initials
    if sPassAK.lower().find(sInitialsAK.lower()) != -1:
        print("Password must not contain user initials.")
        bValidAK = False

    # Loop
    bUpperAK = False
    bLowerAK = False
    bDigitAK = False
    bSpecialAK = False

    for ch in sPassAK:
# Checking uppercase letter
        if ch.isupper():
            bUpperAK = True
# checking lower case letter
        if ch.islower():
            bLowerAK = True
# Checking digit
        if ch.isdigit():
            bDigitAK = True
# Checking special character
        if ch in "!@#$%^*":
            bSpecialAK = True
# Messages printing if any character is missing
    if not bUpperAK:
        print("Password must contain at least 1 uppercase letter")
        bValidAK = False

    if not bLowerAK:
        print("Password must contain at least 1 lowercase letter")
        bValidAK = False

    if not bDigitAK:
        print("Password must contain at least 1 number")
        bValidAK = False

    if not bSpecialAK:
        print("Password must contain at least 1 of these special characters: ! @ # $ % ^ *")
        bValidAK = False

    # Repeating characters Check
    sPrintedAK = ""
    bHeaderAK = False

    for ch in sPassAK:
# If Character appear multiple times
        if sPassAK.count(ch) > 1 and ch not in sPrintedAK:
            if not bHeaderAK:
                print("These characters appear more than once:")
                bHeaderAK = True
# Printing duplicate characters
            print(ch, ":", sPassAK.count(ch), "times")
# Adding character
            sPrintedAK += ch
            # Making password invalid
            bValidAK = False

    # Password is valid
    if bValidAK:
        print("Password is valid and OK to use.")
        break