#Name: Anzhelika Botyan
#Assignment: Real Estate and Files
#Reflection: I liked working with dictionaries, it's really cool to see
#-- them used in real world examples.
#
#-- I struggled with formatting the output and making it align
#-- perfectly, the "$" kept floating away from the rest of the output :(
# --
#
#-- I used the csv module to import the data, I feel like this method is
#-- the most straight forward.(plus you used it in one of your examples that I liked :) )
#
#-- I used 3 dictionaries, they were for Zip totals,City totals, and Property Totals.
#
#--Things I learned:
# ---1) Learned/improved on how to read a file/skip headings
#----2) I learned how to format with the $ not floating away!


# Import the csv module and Path, both will be used in reading a file in

import csv
from pathlib import Path

 # Main function
def main():

#   Code function that takes opens a file and reads it, converts to a list
#   and skips the headings
#    use a try/except to check if file exists


    def getDataInput():
        data_file = Path('RealEstateAnalyzer.csv')
        try:
            with data_file.open(mode='r') as file:

                return list(csv.reader(file))[1:]
        except FileNotFoundError:
            print("RealEstateAnalyzer.csv' not found")
            exit()





#      Create a variable that calls the getDataInput function
#      and returns a list that's stored in a variable
#      Initialize empty lists and dictionaries for later use
    sfileDataAB = getDataInput()
    fpropertyPricesAB = []
    fpropertyTypeAB =  []
    szipCodeAB = []
    scityNameAB = []
    dictCityTotals = {}
    dictZipTotals = {}
    dictPropertyTotals = {}



#    Create a for loop that loops through the list and extracts data by index
#    and appends to lists + strips of unnecessary spaces for clean data
#    perform data validation for each record




    for record in sfileDataAB:
        try:
            fpriceOfPropertyAB = float(record[8])
            fpropertyPricesAB.append(fpriceOfPropertyAB)
        except (IndexError, ValueError):
            print("Invalid or missing price,this record will be skipped")
            continue

        try:
            ftypeOfPropertyAB = record[7].strip()
            fpropertyTypeAB.append(ftypeOfPropertyAB)
        except IndexError:
            print("Missing property type,this record will be skipped")
            fpropertyTypeAB.append("Unknown")  # optional default

        try:
            szipcodeAB = record[2].strip()
            szipCodeAB.append(szipcodeAB)
        except IndexError:
            print("Missing ZIP code, this record will be skipped")
            szipCodeAB.append("Not Found")

        try:
            snameOfCityAB = record[1].strip()
            scityNameAB.append(snameOfCityAB)
        except IndexError:
            print("Missing city Name, this record will be skipped")
            scityNameAB.append("Not Found")
    


 #  Create a second for loop to process data from the lists
    for index in range(len(fpropertyPricesAB)):
        fpriceAB = fpropertyPricesAB[index]
        scityAB = scityNameAB[index]
        szipcodeAB = szipCodeAB[index]
        spropTypeAB = fpropertyTypeAB[index]

    # Create an if else statement to update city,zip,property type totals
        if scityAB in dictCityTotals:
            dictCityTotals[scityAB] += fpriceAB
        else:
            dictCityTotals[scityAB] = fpriceAB


        if szipcodeAB in dictZipTotals:
            dictZipTotals[szipcodeAB] += fpriceAB
        else:
            dictZipTotals[szipcodeAB] = fpriceAB


        if spropTypeAB in dictPropertyTotals:
            dictPropertyTotals[spropTypeAB] += fpriceAB
        else:
            dictPropertyTotals[spropTypeAB] = fpriceAB







#    Create a formatting function to assist in formatting
    def formatValues(value):
        formatted = f"${value:,.2f}"
        return f"{formatted:>{20}}"


#    Create a priceSummary function that takes in the property list and
#    creates min,max,sum,average values and returns them

    def priceSummary(fpropertyPricesAB):
        fminValueAB = min(fpropertyPricesAB)
        fmaxValueAB = max(fpropertyPricesAB)
        ftotalPriceAB = sum(fpropertyPricesAB)
        faveragePriceAB = ftotalPriceAB / len(fpropertyPricesAB)
        #
        return fminValueAB, fmaxValueAB, ftotalPriceAB, faveragePriceAB#


#    Create a getMedian function to determine the median
    def getMedian(fpropertyPricesAB):
        fsortedPricesAB = sorted(fpropertyPricesAB)
        # integer midpoint
        imidAB = len(fsortedPricesAB) // 2

        # If statement for Odd Number Median
        if len(fsortedPricesAB) % 2 == 1:
            return float(fsortedPricesAB[imidAB])
        else:

        # Median for a list w/ an even amount of numbers

            f_left_middleAB = fsortedPricesAB[imidAB - 1]
            f_right_middleAB = fsortedPricesAB[imidAB]

            f_medianAB = (f_left_middleAB + f_right_middleAB) / 2.0
            return (f_medianAB)


#   Print statements w/ f strings  for formatting output
    print("\nPRICE ANALYTICS:")
    fmin_valAB, fmax_valAB, ftotalAB, favgAB = priceSummary(fpropertyPricesAB)
    print(f"{'MINIMUM:':<20}{formatValues(fmin_valAB)}")
    print(f"{'MAXIMUM:':<20}{formatValues(fmax_valAB)}")
    print(f"{'SUM:':<20}{formatValues(ftotalAB)}")
    print(f"{'AVERAGE:':<20}{formatValues(favgAB)}")
    print(f"{'MEDIAN:':<20}{formatValues(getMedian(fpropertyPricesAB))}")
    print("****************************************")
    print()
    print("\nSUMMARY BY PROPERTY TYPE:" )
    for key, value in dictPropertyTotals.items():
        print(f"{key:<20}{formatValues(value)}")
        print("----------------------------------------")
    print("****************************************")

    print("\nSUMMARY BY ZIP CODE: ")
    for key, value in dictZipTotals.items():
        print(f"{key:<20}{formatValues(value)}")
        print("----------------------------------------")
    print("****************************************")
    print()
    print("\nSUMMARY BY CITY: ")
    for key, value in dictCityTotals.items():
        print(f"{key:<20}{formatValues(value)}")
        print("----------------------------------------")
    print("****************************************")








main()





