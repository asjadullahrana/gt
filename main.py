name = "penguin"
age = 15
weight = 38.5
birth_month=12
is_student = True

print("Name :" ,name)
print("Data type of Name is" , type(name))
print("Age :" , age)
print("Data Type of Age is" , type(age))
print("is_student" , is_student)
print("Data Type of is _student is" , type(is_student))
print("weight :" , weight)
print("Data Type of weight is" , type(weight))
print("birth_month" , birth_month )
print("Data Type od birth_month is" , type(birth_month))

print("After Type Casting.......")
age = str(age)
print(age)
print("Data type os age is" , type(age))
weight = int(weight)
print(weight)
print("Data Type of weight is" , type(weight))
birth_month = float(birth_month)
print(birth_month)
print("Data Type od birth_month is" , type(birth_month))