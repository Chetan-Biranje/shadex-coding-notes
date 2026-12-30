# Variable = A container for a value ( string, integer, float, boolean )
#            A variable behaves as if it was the value it contains

print("Hello Word")
print (" i like  Pizza")
print ("It's really good!")

# Strings

first_name = "Chetan Biranje"
food = "pizza"
email = "ChetanChandrakantbiranje@gmil.com"
print(f"Hello {first_name}")
print(f"Hello {food}")
print(f"Hello {email}")

# Integers

age = 25
quantity = 3
num_of_students = 30

print (f"you are {age} years old")
print (f"You are {quantity} items")
print (f"Your class has {num_of_students} students")

# Float
price = 10.99
gpa = 3.2
distance = 5.5

print (f"The price is $ {price}")
print (f"your gpa is : {gpa}")
print (f"your ran {distance}km")


# Boolean

is_student = False
for_sale = True
is_online = False

if for_sale :
    print ("That item is for sale")
else:
    print ("That item is NOT available")

print(f"Are you a student: {is_student}")

if  is_student:
    print("You are a student")
else :
    print("You are NOT a student")

if is_online:
    print("you are online")
else:
    print("You are offline")