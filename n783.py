from datetime import datetime
year, month, day = map(int, input().split())
hour, minute, second = map(int, input().split())
input_date = datetime(year, month, day, hour, minute, second)
now = datetime.now()
delta = abs(now - input_date)
days = delta.days
hours, remainder = divmod(delta.seconds, 3600)
minutes, seconds = divmod(remainder, 60)
print(f"{days} days, {hours} hours, {minutes} minutes, {seconds} seconds")