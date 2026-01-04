import random
import string
n = int(input())
k = int(input())
symbols = string.ascii_lowercase + string.ascii_uppercase + string.digits
for _ in range(k):
    password = ''.join(random.choice(symbols) for _ in range(n))
    print(password)