import json
import math
import os
import random
import sys
import time
from datetime import datetime

print(math.sqrt(25))
print(math.pi)

print(random.randint(1, 10))
print(random.choice(["apple", "banana", "orange"]))

now = datetime.now()
print(now)
print("Wait for 3 seconds...")
time.sleep(3)
print("Done")

print(os.getcwd())

print(sys.version)

data = {'name': 'Rothana', 'age': 75}
print(type(data))

json_string = json.dumps(data)
print(type(json_string))
print(json_string)