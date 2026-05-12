# Name: Ashbala Khan
# Assignment: Planetary Weights Dictionaries
# liked learning how dictionaries and pickle work together in this assignment.
#It was interesting that the program could save the history of users and load it again when the program runs.
#I struggled with understanding how the history dictionary and pickle file work together.
#It took some time to understand how the program saves the data and loads it again when it runs.
#I liked working with dictionaries because they made it easy to store planet names and gravity factors.
#Pickling was interesting because it allows the program to save and load data so the history of users can be remembered.
#I learned how to use dictionaries to organize data such as planet names and gravity factors.
#I learned how to use the pickle module to save and load data so the program can remember previous users.

# pickle allows us to save and load Python objects from files
import pickle


# FUNCTION: showPlanetWeights
# This function:
#Calculates the weight on each planet and Prints the results.
#Stores the results in a dictionary and Returns that dictionary back to the main program.

def showPlanetWeights(sNameAK, fWeightAK, dictPlanetFactorsAK):

    # create a dictionary to store this person's planet weights
    dictPersonWeightsAK = {}

    # print heading message
    print(f"{sNameAK}, here are your weights on our Solar System's planets.")

    # loop through each planet in the gravity dictionary
    for sPlanetAK, fFactorAK in dictPlanetFactorsAK.items():

        # calculate weight on the planet
        fPlanetWeightAK = fWeightAK * fFactorAK

        # store the result in the dictionary
        dictPersonWeightsAK[sPlanetAK] = fPlanetWeightAK

        # the assignment output says "our Moon" instead of just "Moon"
        if sPlanetAK == "Moon":
            print(f"Weight on our Moon:{fPlanetWeightAK:10.2f}")
        else:
            print(f"Weight on {sPlanetAK}:{fPlanetWeightAK:10.2f}")

    # return the dictionary to the main function
    return dictPersonWeightsAK


# FUNCTION: main
# This is the main function that controls the entire program, and It loads history, asks for user input, calls the weight.
# calculation function, and saves the history to a file.
def main():

    # dictionary storing gravity factors for each planet
    # key = planet name
    # value = gravity factor compared to Earth
    dictPlanetFactorsAK = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066
    }

    # name of the file where program history will be stored
    sFileNameAK = "akPlanetaryWeights.db"

    # TRY to load previous history from the pickle file
    try:
        objFileInAK = open(sFileNameAK, "rb")  # open file in read-binary mode
        dictPlanetHistoryAK = pickle.load(objFileInAK)  # load saved dictionary
        objFileInAK.close()

    # if the file does not exist yet, create an empty dictionary
    except:
        dictPlanetHistoryAK = {}

    # Ask the user if they want to see previous history
    sChoiceAK = input("Would you like to see the history y/n: ")

    # if user enters "y", display the saved history
    if sChoiceAK.lower() == "y":

        # loop through each person stored in history
        for sPersonNameAK, dictPersonWeightsAK in dictPlanetHistoryAK.items():

            print(f"{sPersonNameAK}, here are your weights on our Solar System's planets.")

            # loop through each planet weight for that person
            for sPlanetAK, fPlanetWeightAK in dictPersonWeightsAK.items():

                if sPlanetAK == "Moon":
                    print(f"Weight on our Moon:{fPlanetWeightAK:10.2f}")
                else:
                    print(f"Weight on {sPlanetAK}:{fPlanetWeightAK:10.2f}")

    # MAIN PROGRAM LOOP The program keeps running until the user presses Enter
    while True:

        # ask user for their name
        sNameAK = input("What is your name (enter key to quit): ")

        # if the user presses Enter with no name, stop the program
        if sNameAK == "":
            break

        # check if the name already exists in history
        if sNameAK in dictPlanetHistoryAK:
            print(f"{sNameAK} is already in the history file. Enter an unique name.")
            continue

        # Ask the user for their Earth weight

        try:
            fWeightAK = float(input("What is your weight: "))

        # if the user enters something that is not a number
        except:
            print("Invalid weight.")
            continue


        # Call the function that calculates planet weights

        dictPlanetHistoryAK[sNameAK] = showPlanetWeights(
            sNameAK,
            fWeightAK,
            dictPlanetFactorsAK
        )


    # Save the updated history dictionary to the pickle file
    # save dictionary to file
    objFileOutAK = open(sFileNameAK, "wb")
    pickle.dump(dictPlanetHistoryAK, objFileOutAK)
    objFileOutAK.close()


# start the program
main()