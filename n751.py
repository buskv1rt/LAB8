from datetime import datetime
def is_valid_date(day, month, year):
    try:
        datetime(year, month, day)
        return True
    except ValueError:
        return False
while True:
    try:
        day = int(input())
        month = int(input())
        year = int(input())
    except EOFError:
        break
    print(is_valid_date(day, month, year))