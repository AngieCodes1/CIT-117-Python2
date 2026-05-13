# -------------------------------------------------------------
# Name: Anzhelika Botyan
# Assignment: SQL and Python
#
# Reflection:
# I liked being able to see how a database actually works using Python,
# especially how data from different tables can be connected and shown in one report.
#
# I struggled with making sure the data loaded correctly
# from the text files and understanding how the JOINs combined
# the tables to produce the final output.

# DDL is used to define the structure of the database, such as creating tables.
# In my program, I used DDL to create the Employee, Pay, and SocialSecurityMin tables.
# DML works with the data inside the tables. I used it to insert data and run a SELECT JOIN query for the report.
#
#In my code, the SELECT statement uses INNER JOINs to combine the Employee, Pay, and SocialSecurityMin
# tables by matching EmployeeID and Year. This lets me display each employee’s name, earnings,
# and the minimum requirement all in one report.
#
#Two things I learned are how JOINs connect multiple tables
#into one result, and how important it is to set up the tables correctly so the query works.
#

import sqlite3



# Create database tables (only if they don't already exist)

def createTables(dbConnectionAB):

    bTablesAlreadyExistAB = False

    try:
        # Create Employee table
        dbConnectionAB.execute("CREATE TABLE Employee(EmployeeID int, Name text)")

        # Create Pay table
        dbConnectionAB.execute("CREATE TABLE Pay(EmployeeID int, Year int, Earnings real)")

        # Create Social Security minimum table
        dbConnectionAB.execute("CREATE TABLE SocialSecurityMin(Year int, Minimum real)")

    except sqlite3.OperationalError:
        # If tables already exist, we skip creation
        bTablesAlreadyExistAB = True
        print("Tables already exist.")

    return bTablesAlreadyExistAB



# Read Employee file and return list of records

def getEmployeeData():

    with open("Employee.txt", "r") as fileEmployeeAB:
        sAllDataAB = fileEmployeeAB.read()

    lstEmployeeDataAB = sAllDataAB.split("\n")
    return lstEmployeeDataAB



# Read Pay file and return list of records

def getPayData():

    with open("Pay.txt", "r") as filePayAB:
        sAllDataAB = filePayAB.read()

    lstPayDataAB = sAllDataAB.split("\n")
    return lstPayDataAB



# Read Social Security minimum file and return list of records

def getMinimumData():

    with open("SocialSecurityMinimum.txt", "r") as fileMinimumAB:
        sAllDataAB = fileMinimumAB.read()

    lstMinimumDataAB = sAllDataAB.split("\n")
    return lstMinimumDataAB



# Main program

def main():

    # Connect to database
    dbConnectionAB = sqlite3.connect("socialsecurity.db")
    dbCursorAB = dbConnectionAB.cursor()

    # Create tables if needed
    bTablesAlreadyExistAB = createTables(dbConnectionAB)

    iRowsLoadedAB = 0


    # Only load data if tables were just created

    if not bTablesAlreadyExistAB:

        #Load Employee data
        lstEmployeeDataAB = getEmployeeData()
        bSkipHeaderAB = True

        for sRecordAB in lstEmployeeDataAB:

            # Skip header row
            if bSkipHeaderAB:
                bSkipHeaderAB = False
                continue

            # Skip blank lines
            if sRecordAB == "":
                continue

            lstRecordSplitAB = sRecordAB.split(",")

            iEmployeeIDAB = int(lstRecordSplitAB[0])
            sNameAB = lstRecordSplitAB[1]

            # Insert employee into table
            dbCursorAB.execute(f"INSERT INTO Employee(EmployeeID, Name) VALUES({iEmployeeIDAB}, '{sNameAB}')")

            iRowsLoadedAB += 1

        #Load Pay data
        lstPayDataAB = getPayData()
        bSkipHeaderAB = True

        for sRecordAB in lstPayDataAB:

            # Skip header row
            if bSkipHeaderAB:
                bSkipHeaderAB = False
                continue

            # Skip blank lines
            if sRecordAB == "":
                continue

            lstRecordSplitAB = sRecordAB.split(",")

            iEmployeeIDAB = int(lstRecordSplitAB[0])
            iYearAB = int(lstRecordSplitAB[1])
            fEarningsAB = float(lstRecordSplitAB[2])

            # Insert pay record into table
            dbCursorAB.execute(f"INSERT INTO Pay(EmployeeID, Year, Earnings) VALUES({iEmployeeIDAB}, {iYearAB}, {fEarningsAB})")

            iRowsLoadedAB += 1

        #Load Social Security minimum data
        lstMinimumDataAB = getMinimumData()
        bSkipHeaderAB = True

        for sRecordAB in lstMinimumDataAB:

            # Skip header row
            if bSkipHeaderAB:
                bSkipHeaderAB = False
                continue

            # Skip blank lines
            if sRecordAB == "":
                continue

            lstRecordSplitAB = sRecordAB.split(",")

            iYearAB = int(lstRecordSplitAB[0])
            fMinimumAB = float(lstRecordSplitAB[1])

            # Insert minimum requirement into table
            dbCursorAB.execute("INSERT INTO SocialSecurityMin(Year, Minimum) VALUES({iYearAB}, {fMinimumAB})")

            iRowsLoadedAB += 1

    # Save all changes to database
    dbConnectionAB.commit()

    # Generate final report using SQL JOINs


    print("\nSOCIAL SECURITY REPORT\n")

    sSelectStatementAB = """
    SELECT
        Employee.Name,
        Pay.Year,
        Pay.Earnings,
        SocialSecurityMin.Minimum
    FROM Employee
    INNER JOIN Pay
        ON Employee.EmployeeID = Pay.EmployeeID
    INNER JOIN SocialSecurityMin
        ON Pay.Year = SocialSecurityMin.Year
    """

    dbCursorAB.execute(sSelectStatementAB)
    lstResultsAB = dbCursorAB.fetchall()

    # Print report header
    print(
        f"{'Employee Name':<25}"
        f"{'Year':<10}"
        f"{'Earnings':>15}"
        f"{'Minimum':>15}"
        f"{'Include':>10}"
    )

    # Loop through results and print report rows
    for tplRowAB in lstResultsAB:

        sNameAB = tplRowAB[0]
        iYearAB = tplRowAB[1]
        fEarningsAB = tplRowAB[2]
        fMinimumAB = tplRowAB[3]

        # Check if employee meets Social Security requirement
        sQualifiedAB = "Yes" if fEarningsAB >= fMinimumAB else "No"

        print(
            f"{sNameAB:<25}"
            f"{iYearAB:<10}"
            f"{fEarningsAB:>15,.2f}"
            f"{fMinimumAB:>15,.2f}"
            f"{sQualifiedAB:>10}"
        )

    # Close database connection
    dbConnectionAB.close()



# Start program
main()