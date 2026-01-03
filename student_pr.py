# student project report

stu_lst=[
    {
        "name":"Riya",
        "rollno":"1",
        "subject":["Hindi","English","Math","Phy","Chem"],
        "marks":[89,67,90,76,65]
    },
    {
        "name":"Piya",
        "rollno":"2",
        "subject":["Hindi","English","Math","Phy","Chem"],
        "marks":[76,79,98,87,68]
    },
    {
        "name":"Siya",
        "rollno":"3",
        "subject":["Hindi","English","Math","Phy","Chem"],
        "marks":[89,78,79,87,90]
    }
]


def add_stu(stu_lst,name,rollno,subject,marks):
    student={
        "name":name,
        "rollno":rollno,
        "subject":subject,
        "marks":marks
        
}
    stu_lst.append(student)    

def stu_dlt(stu_lst,index):
    stu_lst.pop(index)

def show_stu(stu_lst):
    for student in stu_lst:
            for key,value in student.items():
             print(f"{key}: {value}")

def calc_per(stu_lst):
    for student in stu_lst:
        totalmarks=0
        for i in student["marks"]:
         totalmarks+=i
        print(f"Student total marks {totalmarks}")
        totalsub=0
        totalsub=len(student["subject"])*100
        per=(totalmarks/totalsub)*100
        print(f"Student % {per}")
                 
       
def stu_insert(stu_lst,index,name,rollno,subject,marks):
         student = {
        "name": name,
        "rollno": rollno,
        "subject": subject,
        "marks": marks
    }
         stu_lst.insert(index,student)

print("1. Add the student")
print("2. Delete the student")
print("3. Show the student")
print("4. insert the student")
print("5. Calculate percentage the student")


choose=int(input("enter the any one choice"))
if choose==1:
    name,rollno,subject,marks=(input("Enter the name,rollno,subject,marks")).split()
    add_stu(stu_lst,name,rollno,subject,marks)
    print(stu_lst)

elif choose==2:
    index=int(input("Enter the index")) 
    if(0<=index<len(stu_lst)):
      stu_dlt(stu_lst,index)
      print("Deleted Successfuly")
      print(stu_lst)
    else:
     print("Index does'nt available")


elif choose==3:
    show_stu(stu_lst)
    

elif choose==4:
    index=int(input("Enter the index"))
    name=input("Enter the name")
    rollno=int(input("Enter the rollno"))
    subject=(input("Enter the subject")).split(",")
    marks=list(map(int,input("Enter the marks").split(",")))
    stu_insert(stu_lst,index,name,rollno,subject,marks)
    print("Inserted student successfully")
    print(stu_lst)

elif choose==5:
     calc_per(stu_lst)
     print(stu_lst)        

else:
    print("invalid choice")
        


