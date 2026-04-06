# python object oriented programming
# class Student:
#     roll_no = 101   # data member

#     def studentData(self):   #   inside class
#         print("student information")

# obj = Student()
# print(obj.roll_no)
# obj.studentData()



#contructer can be automaticall create spece for initialize to object
# class Demo:
#     def __init__(self):   # space added
#         print("I am constructor")

#     def msg(self):
#         print("Hello class!")

# obj = Demo()
# #print(obj)
# obj2=Demo()
# obj.msg()


#example
# class Hod:
#     def __init__(self):#constructer
#         self.name='siddhi salkar'
#         self.age=21
#         self.empid=1001
#     def info(self):
#         print("my name is :",self.name)
#         print("my age is:",self.age)
#         print("my emp id :",self.empid)
# obj = Hod()
# obj.info()


#example
# class Hod:
#     def __init__(self,name,age,rollno):
#         self.name=name
#         self.age=age
#         self.rollno=rollno
#     def show(self):
#         print('name= ',self.name)
#         print('age= ',self.age)
#         print('rollno= ',self.rollno)

# obj=Hod('Arjun',45,101)
# obj.show()


#veriable

#instance veriable change sepreter memory for each object
# class New:
#     def __init__(self):
#         self.a=10
# obj1=New()
# obj2=New()
# obj3=New()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# obj1.a=20
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)


#example of instance variable
# class Student:
#     def __init__(self):#constructer
#         self.s_name ="siddhi"
#         self.s_rollno=101 #declare a instance var a constructer
#     def getdata(self):
#         self.s_mb   =28882882888#declare a instance var a constructer

# obj=Student()
# obj.getdata()
# del obj.s_mb
# obj.s_branch ='cs'
# print(obj.__dict__)


#static Variable:- one memory same memory
# class New:
#     a=10#static
#     def __init__(self):
#         self.name='siddhi'#instace var
# obj1=New()
# obj2=New()
# obj3=New()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)
# New.a=50
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)


#CURUDE
# import sys
# class CRUD:
#     def __init__(self):
#         print("student Magement system")
#         self.studentID=[]
#         self.studentName=[]
#         self.studentRollNo=[]
#         self.studentCity=[]
#     def addStudent(self):
#         self.studentID.append(input("enter Student ID:"))
#         self.studentName.append(input("enter student name:"))
#         self.studentRollNo.append(input("enter student rllno:"))
#         self.studentCity.append(input("enter city name:"))

#     def showStudent(self):
#         print("ID:", self.studentID)
#         print("Name:", self.studentName)
#         print("Roll No:", self.studentRollNo)
#         print("City:", self.studentCity)
#         print("----------------------")


# obj=CRUD()
# obj.addStudent()
# obj.showStudent()


# import sys
# class Student: 
#     def __init__(self):
#         print("\nStudent Management System")
#         self.studentID=[]
#         self.studentName=[]
#         self.studentRollNo=[]
#         self.studentCity=[]
#     def add_student(self):
#         self.studentID.append(input("Enter Student_ID: "))
#         self.studentName.append(input("Enter Student Name: "))
#         self.studentRollNo.append(input("Enter Student Roll No: "))
#         self.studentCity.append(input("Enter Student City: "))
#         print("Record Added")

#     def show_students(self):
#         if len(obj.studentID) == 0:
#             print("No Records Found")
#         else:
#             print("Student Records:")
#             print("Student ID\tStudent Name\tStudent Roll No\tStudent City")
#             for i in range(len(obj.studentID)):
#                 print("--------------------------------------------------------------------------------------------------------------------")
#                 print(obj.studentID[i],"\t",obj.studentName[i],"\t",obj.studentRollNo[i],"\t",obj.studentCity[i],"\t")
#                 print()

#     def update_student(self):
#         ID=input("Enter Student ID to update: ")
#         if ID in self.studentID:
#             index=self.studentID.index(ID)
#             print("Student Name: ",self.studentName[index])
#             print("Student Roll No: ",self.studentRollNo[index])
#             print("Student City: ",self.studentCity[index])
#             print()
#             print("1.Update Name")
#             print("2.Update Roll No")
#             print("3.Update City")
#             choice=int(input("Enter your choice: "))
#             if choice == 1:
#                 self.studentName[index]=input("Enter new name: ")
#             elif choice == 2:
#                 self.studentRollNo[index]=input("Enter new roll no: ")
#             elif choice == 3:
#                 self.studentCity[index]=input("Enter new city: ")
#             else:
#                 print("Invalid Choice")
#         else:
#             print("Student ID not found")

#     def delete_student(self):
#         ID=input("Enter Student ID to delete: ")
#         if ID in self.studentID:
#             index=self.studentID.index(ID)
#             print("Student Name: ",self.studentName[index])
#             print("Student Roll No: ",self.studentRollNo[index])
#             print("Student City: ",self.studentCity[index])
#             print()
#             print("Do you really want to delete this record?(y/n): ")
#             choice=input("Enter your choice: ")
#             if choice == 'y':
#                 self.studentID.pop(index)
#                 self.studentName.pop(index)
#                 self.studentRollNo.pop(index)
#                 self.studentCity.pop(index)
#                 print("Record Deleted")
#             else:
#                 print("Record not deleted")
#         else:
#             print("Student ID not found")

# obj = Student()

# while(True):
#     print("\n1.Add Student")
#     print("2.Show Student")
#     print("3.Update Student")
#     print("4.Delete Student")
#     print("5.Exit")
#     choice = int(input("Enter your choice: "))
#     if choice == 1:
#         obj.add_student()
#     elif choice == 2:
#         obj.show_students()
#     elif choice == 3:
#         obj.update_student()
#     elif choice == 4:
#         obj.delete_student()
#     elif choice == 5:
#         sys.exit()
#     else:
#         print("Invalid Choice")


#CRUD Operations
# import sys

# class CRUD:
#     def __init__(self):
#         print("Student Management System")
#         self.studentID = []
#         self.studentName = []
#         self.studentRollNo = []
#         self.studentCity = []

#     def addStudent(self):
#         self.studentID.append(input("Enter student ID: "))   
#         self.studentRollNo.append(input("Enter student roll no: ")) 
#         self.studentName.append(input("Enter student name: "))
#         self.studentCity.append(input("Enter student City: "))
#         print("Student Added Successfully ")

#     def showStudent(self):
#         if len(self.studentID) == 0:
#             print("No records found ")
#         else:
#             print("\n------ Student Table ------")
#             print("{:<15} {:<15} {:<20} {:<15}".format("ID", "Roll No", "Name", "City"))
#             print("-" * 65)

#             for i in range(len(self.studentID)):
#                 print("{:<15} {:<15} {:<20} {:<15}".format(
#                     self.studentID[i],
#                     self.studentRollNo[i],3
#                     self.studentName[i],
#                     self.studentCity[i]
#                 ))

#     def updateStudent(self):
#         sid = input("Enter Student ID to update: ")

#         if sid in self.studentID:
#             index = self.studentID.index(sid)

#             print("\n1. ID\n2. Roll No\n3. Name\n4. City")
#             choice = input("Enter what you want to update: ")

#             if choice == "1":
#                 self.studentID[index] = input("Enter new ID: ")
#             elif choice == "2":
#                 self.studentRollNo[index] = input("Enter new Roll No: ")
#             elif choice == "3":
#                 self.studentName[index] = input("Enter new Name: ")
#             elif choice == "4":
#                 self.studentCity[index] = input("Enter new City: ")
#             else:
#                 print("Invalid choice ")
#                 return

#             print("Student Updated Successfully ")
#         else:
#             print("Student ID not found ")

#     def deleteStudent(self):
#         sid = input("Enter Student ID to delete: ")

#         if sid in self.studentID:
#             confirm = input("Do you really want to delete? (yes/no): ")

#             if confirm.lower() == "yes":
#                 index = self.studentID.index(sid)

#                 self.studentID.pop(index)
#                 self.studentRollNo.pop(index)
#                 self.studentName.pop(index)
#                 self.studentCity.pop(index)

#                 print("Student Deleted Successfully ")
#             else:
#                 print("Delete Cancelled ")
#         else:
#             print("Student ID not found ")


# # Main Menu
# obj = CRUD()

# while True:
#     print("\n------ MENU ------")
#     print("1. Add Student")
#     print("2. Show Students")
#     print("3. Update Student")
#     print("4. Delete Student")
#     print("5. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         obj.addStudent()
#     elif choice == "2":
#         obj.showStudent()
#     elif choice == "3":
#         obj.updateStudent()
#     elif choice == "4":
#         obj.deleteStudent()
#     elif choice == "5":
#         print("Exiting program...")
#         sys.exit()
#     else:
#         print("Invalid choice ")




# 
# class Student:
#     def __init__(self,name,rollno,mob):
#         self.name=name
#         self.rollno=rollno
#         self.mob=mob
#     def display(self):
#         print(self.name,"",self.rollno,"",self.mob)

# stud=Student("prashant",1001,9309238752)
# stud.display()

#statics method
# class Student:
#     @staticmethod
#     def get_personal_detail(firstname,lastname):
#         print("your personal detail=",firstname,lastname)
#     @staticmethod
#     def contact_detail(mobil_no,rollno):
#         print("your contact detail=",mobil_no,rollno)
# Student.get_personal_detail("Gaytri","Bhairavkar")
# Student.get_personal_detail(1381247814,101)




#inheritance
#extending property from one class to another class is called inheritance
#Directly we are getting here reusability concept
#Base class:A class which inherits its property to another is called base class or parent class
# Derived : A class which  propety  inherits


# class College:
#     def college_name(self):
#         print("modern college")
# class Student(College):
#     def Student_info(self):
#         print("Name: siddhi salkar")
#         print("Branch: computer")
# obj=Student()
# obj.college_name()
# obj.Student_info()





#multiple Inheritance
# class College:
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):
#         print("Name: Siddhi Salkar")
#         print("Branch: Computer")

# class Exam(Student, College):   # multiple inheritance
#     def subject(self):
#         print("Subject1: Design Engineering")
#         print("Subject2: Math")
#         print("Subject3: C Language")

# # object of Exam
# obj = Exam()

# obj.college_name()
# obj.student_info()
# obj.subject()


#example
# class SubjMarks:
#     def __init__(self):
#         self.math = int(input("Enter marks of Math: "))
#         self.DE = int(input("Enter marks of DE: "))
#         self.C = int(input("Enter marks of C: "))
#         self.English = int(input("Enter marks of English: "))

# class PractMarks:
#     def __init__(self):
#         self.cpract = int(input("Enter practical marks (C): "))

# class Result(SubjMarks, PractMarks):
#     def __init__(self):
#         SubjMarks.__init__(self)
#         PractMarks.__init__(self)

#     def total(self):
#         if (self.math >= 40 and self.DE >= 40 and 
#             self.C >= 40 and self.English >= 40 and 
#             self.cpract >= 20):
#             print("Pass")
#         else:
#             print("Fail")


# # object
# obj = Result()
# obj.total()



#polymorphism
# class Principal:
#     def role(self):
#         print("I am managing all activity of college")
# class Dean:
#     def role(self):
#         print("Dean = I am decision taking person")
# class Hod:
#     def role(self):
#         print("HOD = I have responsibility of teacher and student")
# class Faculty:
#     def role(self):
#         print("Faculty = I complete syllabus successfully")
# def fun(obj):
#     obj.role()
# # Create objects
# campus = [Principal(), Dean(), Hod(), Faculty()]
# # Call function
# for obj in campus:
#     fun(obj)


#python does not support mthod overloadding

# class Arithmatic:
#     def add(self,a):
#         print(a)
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)
# obj=Arithmatic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,3,6)


# class Arithmatic:
#     def add(self,a=None,b=None,c=None):
#         if a!=None and b!=None:
#             print(a+b)
#         elif a!=None and b!=None :
#             print(a+b+c)
#         else:
#             print("enter atlest two argument")
# obj=Arithmatic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)



#Constructre overloading

# Constructor overloading is not possible in Python
# If we define multiple constructors, the last one will be considered

# class Arithmetic:

#     def __init__(self):
#         print("There is no argument")

#     def __init__(self, a):
#         print("Passing one argument")

#     def __init__(self, a, b):
#         print("Passing two arguments")


# # Object creation
# obj = Arithmetic()
# obj = Arithmetic(10)
# obj = Arithmetic(10, 20)


#python can support overrriding both constructer and method overriding


# class Rbi:
#     def home_loan(self):
#         print("Home Loan=7.5")
#     def car_Loan(self):
#         print("car loan 8%")
# class Sbi(Rbi):
#     def home_loan(self):
#         print("sbi provide home loan=6.5") #overright 
# obj=Sbi()
# obj.home_loan()


# class Rbi:
#     def home_loan(self):
#         print("Home Loan=7.5")
#     def car_Loan(self):
#         print("car loan 8%")
# class Sbi(Rbi):
#     def home_loan(self):
#         print("sbi provide home loan=6.5")
#         super().home_loan()#using supper method acees parents calss method aceess in child classs
# obj=Sbi()
# obj.home_loan()


# class Father:
#     def __init__(self):
#         print("Father:=i am allredy at breafast table")

# class child(Father):
#     def __init__(self):
#         print("child:= i will late for breackfast")
        
# obj=child()

class Father:
    def __init__(self):
        print("Father: I am already at breakfast table")
        super().__init__() 

class Child(Father):
    def __init__(self):
        print("Child: I will be late for breakfast")
        super().__init__()   # correct way to call parent constructor

obj = Child()