# Given an array of years, print all the years that are leap years. (5M) 
# A year is a leap year if it meets either of these conditions 
# Divisible by 400: Any year that can be divided evenly by 400 is a leap year (for example, 1600 and 2000).
# Divisible by 4 and not by 100: Any year that is divisible by 4, as long as it is not divisible by 100, 
# is a leap year (for example, 2004 or 2024). [1, 2, 3]
# Quick Examples
# 2000: Leap year (divisible by 400)
# 2004: Leap year (divisible by 4, not by 100)
# 1900: Not a leap year (divisible by 100, but not by 400)
# 2023: Not a leap year (not divisible by 4)


def leap_year(year):
    if (year%400==0) or (year%4==0 and year%100!=0):
        print("Leap year")
    else:
        print("Not a leap year")
leap_year(2000)
leap_year(2004)
leap_year(1900)
leap_year(2023)
leap_year(2024)            