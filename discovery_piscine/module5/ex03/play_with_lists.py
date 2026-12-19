my_list = [2, 8, 9, 48, 8, 22, -12, 2]
print(my_list)

myset = set()

for i in my_list:
    if i >5:
       myset.add(i + 2)

print(myset)