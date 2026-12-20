import sys

if len(sys.argv) >= 3:
    for param in sys.argv[:0:-1]:
        print(param)
else:
    print("none")
