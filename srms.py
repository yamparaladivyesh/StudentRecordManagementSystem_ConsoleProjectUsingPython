def faculty():
    for i in range(100):
        print("Mention what you want to perform:\n1.Add Student\n2.Remove Student\n3.Update the Student Information\n4.View all Students\n->Type 'Exit' to Exit from Faculty Operations.")
        option=input("\nEnter your Option : ").strip()
        if option=='1': add()
        elif option=='2': remove()
        elif option=='3': update()
        elif option=='4': viewAll()
        else: break

def access():
    for i in range(5):
        o=input("Enter what you want to Access:\n1.View all Students Information\n2.View particular Student Information\n->Type 'Exit' to Exit\nEnter your Option : ").strip()
        if o=='1':viewAll()
        elif o=='2': searchByName()
        else: break

def add():
    name=input("\nEnter Student Name : ").strip()
    globals()[name]={}
    print(f"Enter ID.No, Age and Grade of {name}.")
    for i in range(3):
        value=input()
        if i==0:
            globals()[name]['id']=value
        elif i==1:
            globals()[name]['age']=value
        else:
            globals()[name]['grade']=value
    student[name]=globals()[name]
    print(f"Added {name} Successfully!\n")

def remove():
    name=input("\nEnter the name of the Student you Want to Remove : ").strip()
    del student[name]
    print(f"Removed {name} Successfully!\n")
    
def update():
    name=input("\nEnter Student Name you want to Update Data : ").strip()
    if name in student:
        print("What you want to Update:\n1.id\n2.age\n3.grade")
        o=int(input("Enter your Option : "))
        if o==1: student[name]['id']=input("Enter New id you want to Update : ")
        elif o==2: student[name]['age']=input("Enter New age you want to Update : ")
        elif o==3: student[name]['grade']=input("Enter New grade you want to Update : ")
        else: pass
    else: print(f"{name} not Found!")
    
def viewAll():
    print()
    print(student,"\n")

def searchByName():
    name=input("\nEnter Student Name : ").strip()
    if name in student:
        print(f"Details of {name}:")
        print(student[name])
    else:
        print(f"{name} not Found!")
    
print("\t\t\tWelcome to Student Record Management System")
print("---------------------------------------------------------------------------------------------------------------------")
student={}
for i in range(10):
    print("Are you Faculty or Student or Parent? (Type 'Exit' in your keyboard to Exit out of the Project):")
    user=input("->").strip().lower()
    if user=="faculty": faculty()
    elif user=="student" or user=="parent": access()
    else: break