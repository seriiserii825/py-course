import sys

day = int(input("Day from 1 to 7: "))
if day <= 0 or day > 7:
    print(" from 1 to 7")
    sys.exit()

match day:
    case 6 | 7:
        print("Holiday")
    case _:
        print("Work day")
