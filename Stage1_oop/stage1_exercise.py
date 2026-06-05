class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, name,score):
        self.name = name
        self.score = score
        self.students.append({"name": name, "score": score})
        print("Student Added")

    def save_to_file(self):
        with open("students_score.txt", "w") as f:
            for student in self.students:
                f.write(f"name = {student['name']} , score = {student['score']}\n")
                print("Student Saved")

    def load_from_file(self):
        try:
            with open("students_score.txt", "r") as f:
                content = f.read()
            with open("students_score.txt", "r") as f:
                for student_data in f:
                    print("Student_data :" ,student_data.strip())
                print("Student loaded")
        except FileNotFoundError:
            print("Student file doesn't exist")

manager = StudentManager()
manager.add_student('Veloz99', 85)
manager.add_student("Ada", 90)
manager.save_to_file()
manager.load_from_file()



