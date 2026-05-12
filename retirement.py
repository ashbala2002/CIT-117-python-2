# Name: Ashbala Khan
# Assignment: SQL and Python Retirement Project

# I liked this assignment because it showed me how databases are used in real programs.
# It was interesting seeing Python automatically organize and display employee information.

# I struggled the most with debugging the program and fixing errors when the files were not loading correctly.
# Another challenge was understanding how the SQL query matched data from different tables.

# Decorators are tools that can add extra behavior to functions.
# They help programmers avoid repeating the same code many times.

# DDL statements were used to build the database structure by creating tables.
# DML statements were used to place data into the tables and work with the records.

# The SQL SELECT Join statement connected employee records, yearly earnings,
# and social security minimum values into one combined result.
# This helped the program compare employee earnings with the required minimum amount.

# 1. I learned how databases can store and organize information efficiently.
# 2. I learned how Python can communicate with SQL to retrieve and display data.

import sqlite3
import os

AK_db = sqlite3.connect("retirement.db")
AK_cursor = AK_db.cursor()

# PART 1

AK_cursor.execute("CREATE TABLE IF NOT EXISTS Employee (EmployeeID INTEGER, Name TEXT)")
AK_cursor.execute("CREATE TABLE IF NOT EXISTS Pay (EmployeeID INTEGER, Year INTEGER, Earnings REAL)")
AK_cursor.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin (Year INTEGER, Minimum REAL)")

AK_cursor.execute("DELETE FROM Employee")
AK_cursor.execute("DELETE FROM Pay")
AK_cursor.execute("DELETE FROM SocialSecurityMin")

AK_files = [
    ("employee id.txt", "Employee"),
    ("pay.txt", "Pay"),
    ("social security minimum.txt", "SocialSecurityMin")
]

for AK_fileName, AK_tableName in AK_files:
    if not os.path.exists(AK_fileName):
        print("Missing file:", AK_fileName)
        quit()

    with open(AK_fileName, "r") as AK_file:
        next(AK_file)

        for AK_line in AK_file:
            AK_data = AK_line.strip().split(",")

            if AK_tableName == "Employee":
                AK_cursor.execute("INSERT INTO Employee VALUES (?, ?)", AK_data)

            elif AK_tableName == "Pay":
                AK_cursor.execute("INSERT INTO Pay VALUES (?, ?, ?)", AK_data)

            else:
                AK_cursor.execute("INSERT INTO SocialSecurityMin VALUES (?, ?)", AK_data)

AK_db.commit()
print("PART 1 COMPLETE\n")


# PART 2

AK_cursor.execute("""
SELECT Employee.Name, Pay.Year, Pay.Earnings, SocialSecurityMin.Minimum
FROM Employee
JOIN Pay ON Employee.EmployeeID = Pay.EmployeeID
JOIN SocialSecurityMin ON Pay.Year = SocialSecurityMin.Year
ORDER BY Employee.Name, Pay.Year
""")

print(f"{'Employee Name':20} {'Year':8} {'Earnings':15} {'Minimum':15} Include")
print("-" * 75)

for AK_name, AK_year, AK_earnings, AK_minimum in AK_cursor.fetchall():
    AK_result = "Yes" if float(AK_earnings) >= float(AK_minimum) else "No"

    print(
        f"{AK_name:20}"
        f"{AK_year:<8}"
        f"{float(AK_earnings):15,.2f}"
        f"{float(AK_minimum):15,.2f} "
        f"{AK_result}"
    )

AK_db.close()