class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def diaplay(self):
        print("name",self.name)
        print("marks",self.marks)
    def grade(self):
        if self.marks >=90:
            print("first")
        else:
            print("fail")
n=int(input("enter number of student"))
for i in range(n):
    name=input("enter name")
    marks=int(input("enter marks"))
    s=student(name,marks)
    s.diaplay()
    s.grade()