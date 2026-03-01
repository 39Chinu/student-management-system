pila=[]# initial to stored the students data
def get_students():# this is used to check valid name or not
    if len(pila)==0:
        return "list is empty"
    return pila
def add_student(name, age,mark):
    if len(name)==0:
        return "enter valid name"
    elif age<=0:
        return "enter valid age"
    elif mark<0:
        return "enter valid mark"
    stu={
        "name":name,
        "age":age,
        "mark":mark
    }
    pila.append(stu)
    return f"added {name}  "
def student_delete():
    if len(pila)==0:
        print("nothing to delete already empty list ")
    pila.pop()
    return pila




"""print(add_student(
    name=input("enter the name of the student: "),
    age=int(input("enter the age of the student: ")),
    mark=int(input("enter the mark: "))
))"""

#6372575284
