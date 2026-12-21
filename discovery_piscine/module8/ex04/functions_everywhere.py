import sys

def shrink(word):
    print(word[:8])

def enlarge(word):
    print(word + "Z" * (8 - len(word)))


if len(sys.argv) == 1:
    print("none")
else:
    for word in sys.argv[1:]:
        if len(word) > 8:
            shrink(word)
        elif len(word) < 8:
            enlarge(word)
        else:
            print(word)
