# Name: Ashbala Khan
# Assignment: Real Estate
# Code Name: realestateanalyzer

# 1. What did you like about this assignment?
# I liked working on running the file in python code. its first time I did it.

# 2. What did you struggle with?
# I struggled with understanding how to use one loop to handle multiple tasks like calculations and dictionary updates.

# 3. What type of file processing did you use?
# readlines() and split(",").

# 4. How many dictionaries did you use?
# dictcitysalesak, dictzipsalesak, and dicttypesalesak

# 5. What are two things you learned?
# 1. How to store and organize data from a file into a list for further processing.
# 2. How to use one loop efficiently to calculate values and update data structures.

# File Handling
def getdatainput():
    try:
        with open("RealEstateData.csv", "r") as finputfileak:
            return finputfileak.readlines()
    except FileNotFoundError:
        print("File not found.")
        return []

# Data Extraction
def extractdata(lstfieldsak):
    scityak, szipak, stypeak = lstfieldsak[1], lstfieldsak[2], lstfieldsak[7]
    fpriceak = float(lstfieldsak[8])
    return scityak, szipak, stypeak, fpriceak

# Updating Dictionary
def addtosummary(dicttotalsak, skeyak, famountak):
    if skeyak in dicttotalsak:
        dicttotalsak[skeyak] += famountak
    else:
        dicttotalsak[skeyak] = famountak

# Median
def getmedian(lstvaluesak):
    icountak = len(lstvaluesak)

    if icountak == 0:
        return 0.0

    imidak = icountak // 2

    if icountak % 2 == 1:
        return lstvaluesak[imidak]
    else:
        return (lstvaluesak[imidak - 1] + lstvaluesak[imidak]) / 2

# Output
def printsummary(dicttotalsak, stitleak):
    print("\n" + stitleak)
    for skeyak in dicttotalsak:
        print("{:<20} ${:,.2f}".format(skeyak, dicttotalsak[skeyak]))

# Main Processing
def processrecords(lstrecordsak):
    # List stores all prices
    lstpricesak = []
# Dictionaries stores group total
    dictcitysalesak = {}
    dictzipsalesak = {}
    dicttypesalesak = {}
# Variable for calculation
    ftotalak = 0.0
    fminak = 0.0
    fmaxak = 0.0
    bfirstpriceak = True

    iindexak = 1
# One main loop
    while iindexak < len(lstrecordsak):
        srecordak = lstrecordsak[iindexak]

        if srecordak.strip() != "":
            lstfieldsak = srecordak.strip().split(",")

            scityak, szipak, stypeak, fpriceak = extractdata(lstfieldsak)

            lstpricesak.append(fpriceak)

            addtosummary(dictcitysalesak, scityak, fpriceak)
            addtosummary(dictzipsalesak, szipak, fpriceak)
            addtosummary(dicttypesalesak, stypeak, fpriceak)

            ftotalak += fpriceak

            if bfirstpriceak:
                fminak = fpriceak
                fmaxak = fpriceak
                bfirstpriceak = False
            else:
                if fpriceak < fminak:
                    fminak = fpriceak
                if fpriceak > fmaxak:
                    fmaxak = fpriceak

        iindexak += 1

    return lstpricesak, dictcitysalesak, dictzipsalesak, dicttypesalesak, ftotalak, fminak, fmaxak

# MAin Function
def main():
    lstrecordsak = getdatainput()

    if len(lstrecordsak) == 0:
        return

    lstpricesak, dictcitysalesak, dictzipsalesak, dicttypesalesak, ftotalak, fminak, fmaxak = processrecords(lstrecordsak)

    lstpricesak.sort()

    favgak = ftotalak / len(lstpricesak)
    fmedianak = getmedian(lstpricesak)
# Output
    print("Minimum   ${:,.2f}".format(fminak))
    print("Maximum   ${:,.2f}".format(fmaxak))
    print("Sum       ${:,.2f}".format(ftotalak))
    print("Average       ${:,.2f}".format(favgak))
    print("Median    ${:,.2f}".format(fmedianak))

    printsummary(dictcitysalesak, "Summary by City")
    printsummary(dictzipsalesak, "Summary by Zip")
    printsummary(dicttypesalesak, "Summary by Property Type")


main()