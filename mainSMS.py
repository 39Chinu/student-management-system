import student as s,teacher as p,course as c
print("please enter a choice")
while True:
    print("1. For Student")
    print("2. For Teacher")
    print("3. For Course")
    print("4. to See All")
    print("0. For delete")
    print("5. Break or to get back from delete section")
    button=input("enter your choice")

    if button =="1":
          print(s.add_student(
          name=input("enter the student name: "),
          age=int(input("enter students age: ")),
          mark=int(input("enter students mark: "))
          ))
    elif button =="2":
          print(p.add_teacher(
          teacher_name=input("enter the teacher name: "),
          subject=input("enter the subject name: ")
          ))
    elif button=="3":
          print(c.add_course(
          courser=input("enter the course namee: "),
          faculty=input("enter the faculty name: ")
          ))
    elif button=="4":
        print(s.get_students())
        print(p.get_teachers())
        print(c.get_course())

    elif button=="0":
        print("what you want to delete?")
        while True:
            print("1.  Student")
            print("2.  Teacher")
            print("3.  Course")
            choice=input("enter your choice: ")
            if choice =="1":
                print(s.student_delete())
            elif choice=="2":
                print(p.teacher_delete())
            elif choice=="3":
                print(c.course_delete())
            else:
                print("use valid number")
                break
    elif button=="5":
        print("thanks for using")
    else:
        print("use a valid choice")

"""print(s.get_students())
print(p.get_teachers())
print(c.get_course())"""
"""def student_delete():
    pila.pop()
    return pila"""


