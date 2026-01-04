import os
while True:
    filename = input()
    if not filename:
        break
    print(os.path.isfile(filename))