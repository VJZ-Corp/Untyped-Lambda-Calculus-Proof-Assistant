"""
IMPORTANT

This file is mostly for DEBUGGING PURPOSES!! (with some exceptions)
"""

# Code from https://stackoverflow.com/questions/287871/how-do-i-print-colored-text-to-the-terminal
class bcolors:
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    BOLD = '\033[1m'
    ENDC = '\033[0m'
    UNDERLINE = '\033[4m'

doLogging = False

# debug
def log(*args, end="\n"):
    if doLogging:
        print(" ".join([str(i) for i in args]), end=end)

def error(*args):
    print(bcolors.FAIL + bcolors.BOLD + " ".join([str(i) for i in args]) + bcolors.ENDC)