# name = "Ashutosh Shukla"
# age = 22
# height= 6.0
# is_student=True

# print(name , age ,"My height is " ,height ,is_student)

# print(type(name)) #used to check type of vairable

# # name =input("enter you name") #input from user
# # print(name)

# age=(int(input("Enter your age : ")))
# print(age)
# print(f"My name is {name} and age is {age}")

# print(a + b)  # 13
# print(a - b)  # 7
# print(a * b)  # 30
# print(a / b)  # 3.33
# print(a % b)  # 1 (remainder)
# print(a == b)  # False
# print(a != b)  # True
# print(a > b)   # True
# print(a < b)   # False
# print(age > 18 and age < 25)  # True
# print(age > 18 or age < 10)   # True
# print(not(age > 18))          # False
# if marks >= 90:
#     print("Grade A")
# elif marks >= 75:
#     print("Grade B")
# elif marks >= 50:
#     print("Grade C")
# else:
#     print("Fail")

# for i in range(1, 6):
#     print(i)

# -------------List---------ordered,mutuable allow duplicates----------
#num =[1,2,3,4,5]

#Dictionary
# student = {
#     "name": "Ashutosh",
#     "age": 21
# }
#tuples -----immutable 
#my_tuple = (10, 20, 30, 20)

#Sets -----unordered mutuable and no dupli-----
#my_set = {10, 20, 30, 20}


# def greet(name):
#     return f"Hello {name}"

# print(greet("ashu"))



# try:
#     num = int(input("Enter number: "))
#     print(10 / num)
# except:
#     print("Error occurred")


# class Student:
#     def __init__(self, name):
#         self.name = name

#     def show(self):
#         print(self.name)

# s1 = Student("Ashutosh")
# s1.show()


#------------------------------------------Class and object----------------
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def show(self):
#         print(f"Name: {self.name}, Age: {self.age}")

# # Object creation
# s1 = Student("Ashutosh", 21)
# s2 = Student("Rahul", 22)

# s1.show()
# s2.show()


#--------------------------------Encapsulation--------------

# class Bank:
#     def __init__(self):
#         self.__balance = 1000   # private variable

#     def deposit(self, amount):
#         self.__balance += amount

#     def get_balance(self):
#         return self.__balance

# b = Bank()
# b.deposit(500)

# print(b.get_balance())

# # print(b.__balance) ❌ ERROR (private)


#--------------------------------inheritance

# class Person:
#     def __init__(self, name):
#         self.name = name

#     def show(self):
#         print(self.name)

# class Student(Person):   # inheritin
#     def study(self):
#         print("Studying")

# s = Student("Ashutosh")
# s.show()
# s.study()



#list comprehension and dict comprehension
# ashu=["  ID^"," ^Name","Age"]


# print([p.strip().lower().replace("^","_")for p in ashu])
# print([p.lower().strip().replace("^","_")for p in ashu ])

# import numpy as np
# import pandas as pd

# arr=np.array([[1,2,3],[4,5,6],[7,8,9]])

# arr=arr*2
# print(arr)

# matrix=np.arange(0,30).reshape(5,6)
# print(matrix)



import pandas as pd
# # DataFrame creation
data=pd.DataFrame(
    {
        "ID":[1,2,3],
        "Name":["Ashutosh","Rahul","Satyarth"],
        "Age":[21,22,20]
    }
)

# print(data)
# print(type(data))
# print(data.columns)
# print(data.dtypes)
#print(data.head())

df=pd.read_csv("yahoo_finance.csv")
# print(df.head())
# df.info()


# names=df["shortName"]
# print(names.head())

# subset=df[["shortName","longName"]]
# print(subset.head())

# nn Select columns / rows nnnnnnnnnnnnnnnnnnnnnnnnnnnnn
# names   = df["name"]                     # Series
# subset  = df[["id","name","salary"]]     # DataFrame
# it_staff = df[df["dept"] == "IT"]
# high_pay = df[df["salary"] > 65000]
# filtered = df[(df["dept"]=="Sales") & (df["salary"]>60000)]
# # nn Add / modify columns nnnnnnnnnnnnnnnnnnnnnnnnnnnnnn
# df["salary_k"] = df["salary"] / 1000
# df["level"]    = df["salary"].apply(lambda x: "Senior" if x>75000 else "Junior")
# # nn Drop columns / rows nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn
# df_clean = df.drop(columns=["score"])
# df_nodup = df.drop_duplicates(subset=["name"])

# df["level"] = df["salary"].apply(
#     lambda x: "Senior" if x > 75000 else "Junior"
# )
#apply fucntion applied to every row of the column
#drop_duplicates() remove duplicates
#drop_duplicates(subset=["name"]) remove duplicates based on name column
#drop(columns=["score"]) remove score column


# df.isnull().sum() #check null values
# print(df.isnull().sum())

    # df.dropna()#drop rows with null values
    # df.fillna(0) #fill null values with 0

#git just testing  sfdf