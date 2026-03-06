x = range(6)

print(x) # The range
print(list(x)) # List of the range

a = 5
b = "hello"


b=a

print(b)

x = 1    # int
y = 2.8  # float
z = 1j   # complex

#convert from int to float:
r= float(x)

#convert from float to int:
s = int(y)

#convert from int to complex:
t = complex(z)

print(r)
print(s)
print(t)


import random

print(random.randrange(30, 50))


# Get the character at position 1 (remember that the first character has the position 0):
q = "Hello, World!"
print(q[8])

# The len() function returns the length of a string:
f = "Hello, World!"
print(len(f))

g = "boabe"
print(len(g))


# if else prac...
# Check if "free" is present in the following text:
txt = "The best things in life are not free!"
print("free" in txt)

exe = "The dumb fox jumped into the whales mouth like a courageous fool"
print("could" in exe)


com = "The best things in life are free!"
if "free" in com:
  print("Yes, 'free' is present. But the sentence is a lie")

ftx = "Life is a bliss for the ignorant but only at times"
if "bless" in ftx:
  print("Bless is indeed in the sentence")
else:
  print("Tis not in the sentence child")


lush = "The world is full of delirious people making us go backwards anytime there's a step needed to be taken forward, fight for domination, for your freedom  you numbskull"
if "free" in lush:
  print("Free is indeed present.")
if "free" not in lush:
  print("Brainless bum")

MadU = "Wake up to reality, nothing goes as planned in this accursed world. The more you live, the more you realize that only pain"
if "pain" in MadU:
  print("Tis but true in such a reality we live in")
else:
  print("Noting is permanent, tis both good and bad news")