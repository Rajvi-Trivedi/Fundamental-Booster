print("welcome to the interactive personal data collector!")\
    
name = str(input("enter your name:"))
age = int(input("enter your age:"))
height = float(input("enter your height:"))
fav_number = int(input("enter your favourite number:"))

print("THANK YOU! HERE IS THE INFORMATION WE'VE COLLECTED")

a = age

birth_year = 2025-a

print("name:",name,("type:",type(name)),"Memory adress:",id(name))
print("age:",age,("type:",type(age)),"Memory adress:",id(age))
print("height:",height,("type:",type(height)),"Memory adress:",id(height))
print("fav_number:",fav_number,("type:",type(fav_number)),"Memory adress:",id(fav_number))

print("YOUR BIRTHYEAR IS APPROXIMATELY:",birth_year,("based on your age of",a))

print("THANK YOU! FOR USING THE PERSONAL DATA COLLECTOR, GOODBYE!")

