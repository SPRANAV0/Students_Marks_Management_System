def add_student(students,student_id,name,mark): 
    if student_id==None:
        return "Student ID cannot be None"
    if student_id.isalpha():
        return "Invalid Student ID, Student ID should not be alphabetic"
    if not student_id.isdigit():
        return "Student ID should contain only digits"
    if int(student_id)<=0:
        return "Invalid Student ID, Student ID must be a positive integer"
    if student_id in students:
        return "Student ID already exists"
    if name==None:
        return "Student name cannot be None"
    if mark==None:
        return "Student mark cannot be None"
    if mark<0 or mark>600:
        return "Invalid mark (mark must be between 0 and 600)"
    students[student_id]=(student_id,name,mark)
    return "Student added successfully"
def display_students(students):
    if not students:
        return "No Students to display"
    else:
        print(f"{'Student ID':<12}{'Name':<30}{'Mark'}") 
        for i in students:
            print(f"{students[i][0]:<12}{students[i][1]:<30}{students[i][2]}")
def search_student(students,student_id):
        if student_id==None:
                    return "Student ID cannot be None"
        if student_id.isalpha():
         return "Invalid Student ID, Student ID should not be alphabetic"
        
        if not student_id.isdigit():
         return "Student ID should contain only digits"
        if int(student_id)<=0:
         return "Invalid Student ID, Student ID must be a positive integer"
        
        if students:
         print(f"{'Student ID':<12}{'Name':<30}{'Mark'}")
         for i in students:
            if i==student_id:
                return f"{students[student_id][0]:<12}{students[student_id][1]:<30}{students[student_id][2]}"       
        else:
            return "No Students to display"
def average_mark(students):
    if students:
     sum=0
     for i in students:
        sum=sum+students[i][2]
     return sum/len(students)
    else:
        return "No Students to display"
def students_above_mark(students,mark):
    if mark==None:
            return "Student mark cannot be None"
    if mark<0 or mark>600:
            return "Invalid mark (mark must be between 0 and 600)"
    if not students:
        return "No Students to display"
    print(f"{'Student ID':<12}{'Name':<30}{'Mark'}")
    for i in students:
        if students[i][2]>mark:
            print(f"{students[i][0]:<12}{students[i][1]:<30}{students[i][2]}")
    else: 
        return "Student not found"
def highest_mark_student(students): 
    
  if not students:
      return "No Students to display"
  highest=0
  student=None
  for i in students:
        if students[i][2]>highest:
            highest=students[i][2]
            student=students[i]
  return student

def main(students):
    
    while True:
        print(
              """
              1.Add Student
              2.Display All Students
              3.Search Student
              4.Average Mark of Students
              5.Students above the given mark
              6.Student with highest mark
              7.Exit 
                
              """
              )
        choice=int(input("Enter your Choice: "))
        if choice==1:
            student_id=input("Student ID: ")
            name=input("Name: ")
            mark=float(input("Mark: "))
            print(add_student(students,student_id,name,mark))
        elif choice==2:
            print(display_students(students))
        elif choice ==3:
            student_id=input("Student ID: ")
            print(search_student(students,student_id))
        elif choice==4:
            print("Average Mark is : ",average_mark(students))
        elif choice==5:
            mark=int(input("Mark: "))
            students_above_mark(students,mark)
        elif choice==6:
            print(highest_mark_student(students))
        elif choice==7:
            break
        else:
            print("Invalid input try again")

students={}
main(students)
            
        
            
        
        
            
     
    
