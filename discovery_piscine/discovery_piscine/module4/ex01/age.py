# Please tell me your age: 15
# You are currently 15 years old.
# In 10 years, you'll be 25 years old.
# In 20 years, you'll be 35 years old.
# In 30 years, you'll be 45 years old.


age = int(input("please tell me your age: "))
print(f"You are currently {age} years old.")

for i in range(10, 31, 10):
    print(f"In {i} years, you'll be {age + i} years old.")