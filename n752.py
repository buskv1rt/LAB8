import os
import time
filename = input()
mod_time = os.path.getmtime(filename)
create_time = os.path.getctime(filename)
print("Last modified:", time.ctime(mod_time))
print("Created:", time.ctime(create_time))