l=[]
def get_course():
    if len(l)==0:
        return "list is empty"
    return l
def add_course(courser, faculty):
    if len(courser)==0:
        return "enter a valid course"
    elif len(faculty)==0:
        return "enter a valid faculty name"
    i={
        "course":courser,
        "faculty":faculty
    }
    l.append(i)
    return f"course {courser} is added with {faculty} name"

def course_delete():
    if len(l)==0:
        print("nothing to delete already empty list ")
    l.pop()
    return l


"""add_course(
    courser=input("enter the course name: "),
    faculty=input("enter the faculty name: ")
)"""
