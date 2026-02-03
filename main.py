class Student:
    def __init__(self, name):
        self.name = name
        self.attendance = []

    def mark(self, status):
        self.attendance.append(status)

    def percent(self):
        if not self.attendance:
            return 0
        return (self.attendance.count("bor") / len(self.attendance)) * 100


class School:
    def __init__(self):
        self.students = []

    def add_student(self, s):
        self.students.append(s)

    def mark_attendance(self, index, status):
        self.students[index].mark(status)

    def report(self):
        for s in self.students:
            print(s.name, "| Davomat:", f"{s.percent():.1f}%")


school = School()

while True:
    print("\n1.Talaba 2.Belgilash 3.Hisobot 0.Exit")
    c = input(">>> ")

    if c == "1":
        school.add_student(Student(input("Ism: ")))
    elif c == "2":
        school.mark_attendance(int(input("Index: ")), input("bor/yo‘q: "))
    elif c == "3":
        school.report()
    elif c == "0":
        break
