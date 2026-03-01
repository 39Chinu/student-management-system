teach=[]
def get_teachers():
    if len(teach)==0:
        return "list is empty"
    return teach
def add_teacher(teacher_name,subject):
    if len(teacher_name)==0:
        return "enter a valid teacher name"
    elif len(subject)==0:
        return "enter a valid subject name"
    tu={
        "teacher_name":teacher_name,
        "subject":subject
    }
    teach.append(tu)
    return f"added {teacher_name} teacher "
def teacher_delete():
    if len(teach)==0:
        print("nothing to delete already empty list ")
    teach.pop()
    return teach


"""add_teacher(
    teacher_name=input("enter the teacher name: "),
    subject =input("enter the subject")
)"""
