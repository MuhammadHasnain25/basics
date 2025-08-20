print("Hello, World!")



a = 150
b = (200) 
print (b)





a = 38
b = ('hello')
c = ('1.2.3.4.5')
d = ('g')
print (a,d)





if 5 > 2:
 print("Five is greater than two!")
print("Five is greater than two!")





x = 4       # x is of type int
x = "Sally" # x is now of type str
print (x)





x = str(3)    # x will be '3'
y = int(3)    # y will be 3
z = float(3)  # z will be 3.0





x = 5
y = "John"
print(type(x))
print(type(y))





# Legal variable names

myvar = "John"
my_var = "John"
_my_var = "John"
myVar = "John"
MYVAR = "John"
myvar2 = "John"





x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)





x = y = z = "Orange"
print(x)
print(y)
print(z) 




fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)




x = "Python "
y = "is "
z = "awesome"
print(x + y + z)






def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)




# Python has the following data types built-in by default, in these categories:

# Text Type:	str
# Numeric Types:	int, float, complex
# Sequence Types:	list, tuple, range
# Mapping Type:	dict
# Set Types:	set, frozenset
# Boolean Type:	bool
# Binary Types:	bytes, bytearray, memoryview
# None Type:	NoneType





x = bytearray(5)

#display x:
print(x)

#display the data type of x:
print(type(x)) 







x = float(1)     # x will be 1.0
y = float(2.8)   # y will be 2.8
z = str("3.8.6.")   # z will be 3.0
w = bool("hasnain") # w will be 4.2
print (x,y,z,w)





#convert from int to float:
x = float(1)

#convert from float to int:
y = int(2.8)

#convert from int to complex:
z = complex(1)

print(x)
print(y)
print(z)

print(type(x))
print(type(y))
print(type(z))




import random
print(random.randrange(1, 100))




a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(a)




for x in "banana":
  print(x)



a = "Hello, World!"
print(len(a))






txt = "The best things in life are free!"   # Check if "free" is present in the following text:
print("free" in txt)





a = "Hello, World!"
print(a.upper())



a = "Hello, World!"
print(a.lower())



              #  remove space
a = " Hello, World! "
print(a.strip())




a = "Hello, World!"
print(a.replace("H", "J"))






a = "Hello, World!"
print(a.split(",")) # returns ['Hello', ' World!'] 




age = 36
txt = f"My name is John, I am {age}"
print(txt)






print(10 > 9)
print(10 == 9)
print(10 < 9)



a = 200
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")





print(bool("Hello"))
print(bool(15))



def myFunction() :
  return True

if myFunction():
  print("YES!")
else:
  print("NO!")


