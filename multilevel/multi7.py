class person:
    def greet(self):
        print("hello from person")
class student(person):
    def study(self):
        print("student is studying")
class Employee(person):
    def work(self):
        print("Employee is working")
class Intern(student,Employee):
    def intern_task(self):
        print("Intern is doing assigned tasks")
stu=student()
emp=Employee()
intrn=Intern()
stu.greet()
stu.study()
emp.greet()
emp.work()
intrn.greet()
intrn.study()
intrn.work()
intrn.intern_task()