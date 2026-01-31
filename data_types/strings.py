import sys
import time



def typewriter(char):
    for letter in char:
        sys.stdout.write(letter)
        sys.stdout.flush()
        time.sleep(0.1)

typewriter()
        