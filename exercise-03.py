import tkinter as tk
from tkinter import messagebox

#list of students with their corresponding scores
students = [
    {"number": 1345, "name": "John Curry", "coursework": [8, 15, 7], "exam": 45},
    {"number": 2345, "name": "Sam Sturtivant", "coursework": [14, 15, 14], "exam": 77},
    {"number": 9876, "name": "Lee Scott", "coursework": [17, 11, 16], "exam": 99},
    {"number": 3724, "name": "Matt Thompson", "coursework": [19, 11, 15], "exam": 81},
    {"number": 1212, "name": "Ron Herrema", "coursework": [14, 17, 18], "exam": 66},
    {"number": 8439, "name": "Jake Hobbs", "coursework": [10, 11, 10], "exam": 43},
    {"number": 2344, "name": "Jo Hyde", "coursework": [6, 15, 10], "exam": 55},
    {"number": 9384, "name": "Gareth Southgate", "coursework": [5, 6, 8], "exam": 33},
    {"number": 8327, "name": "Alan Shearer", "coursework": [20, 20, 20], "exam": 100},
    {"number": 2983, "name": "Les Ferdinand", "coursework": [15, 17, 18], "exam": 92},
]

#calculates student's final mark
def total_coursework(cw):
    return sum(cw)

def calc_percent(cw, exam):
    total = total_coursework(cw) + exam
    percent = (total / 160) * 100
    return round(percent, 2)

def calc_grade(p):
    if p >= 70:
        return "A"
    elif p >= 60:
        return "B"
    elif p >= 50:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

#app configuration
class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record Manager")
        self.root.geometry("600x450")
        self.root.config(bg="white")
        self.font_title = ("Arial", 14, "bold")
        self.font_text = ("Arial", 11)
        self.main_menu()

#program closes when the user exits the app
    def clear_window(self):
        for w in self.root.winfo_children():
            w.destroy()

    def main_menu(self):
        self.clear_window()
        title = tk.Label(self.root, text="STUDENT RECORD MANAGER", font=self.font_title, bg="white", fg="black")
        title.pack(pady=20)

        tk.Button(self.root, text="1. View All Student Records", font=self.font_text,
                  bg="gray90", fg="black", width=40, command=self.view_all).pack(pady=5)
        tk.Button(self.root, text="2. View Individual Student Record", font=self.font_text,
                  bg="gray90", fg="black", width=40, command=self.search_student).pack(pady=5)
        tk.Button(self.root, text="3. Show Student with Highest Mark", font=self.font_text,
                  bg="gray90", fg="black", width=40, command=self.show_highest).pack(pady=5)
        tk.Button(self.root, text="4. Show Student with Lowest Mark", font=self.font_text,
                  bg="gray90", fg="black", width=40, command=self.show_lowest).pack(pady=5)
        tk.Button(self.root, text="Exit", font=self.font_text,
                  bg="gray80", fg="black", width=40, command=self.root.quit).pack(pady=15)

    def view_all(self):
        self.clear_window()
        lbl = tk.Label(self.root, text="ALL STUDENT RECORDS", font=self.font_title, bg="white")
        lbl.pack(pady=10)

        text_box = tk.Text(self.root, width=70, height=18, bg="white", fg="black", font=("Arial", 10))
        text_box.pack()

        total_percent = 0
        for s in students:
            cw_total = total_coursework(s["coursework"])
            percent = calc_percent(s["coursework"], s["exam"])
            grade = calc_grade(percent)
            total_percent += percent

            text_box.insert(tk.END, f"Name: {s['name']}\n")
            text_box.insert(tk.END, f"Student No: {s['number']}\n")
            text_box.insert(tk.END, f"Coursework Total: {cw_total} | Exam: {s['exam']}\n")
            text_box.insert(tk.END, f"Overall %: {percent}% | Grade: {grade}\n")
            text_box.insert(tk.END, "-" * 55 + "\n")

        count = len(students)
        avg = total_percent / count if count else 0
        text_box.insert(tk.END, f"\nTotal Students: {count}\nAverage Percentage: {avg:.2f}%\n")

        tk.Button(self.root, text="Back to Menu", command=self.main_menu, font=self.font_text,
                  bg="gray85", fg="black").pack(pady=10)

    def search_student(self):
        self.clear_window()
        lbl = tk.Label(self.root, text="SEARCH STUDENT RECORD", font=self.font_title, bg="white")
        lbl.pack(pady=10)
        tk.Label(self.root, text="Enter Student Name or Number:", bg="white", font=self.font_text).pack()
        self.entry = tk.Entry(self.root, width=30, font=self.font_text, bg="gray95")
        self.entry.pack(pady=5)
        tk.Button(self.root, text="Search", command=self.find_record, font=self.font_text,
                  bg="gray85", fg="black").pack(pady=5)
        tk.Button(self.root, text="Back to Menu", command=self.main_menu, font=self.font_text,
                  bg="gray85", fg="black").pack(pady=5)

    def find_record(self):
        key = self.entry.get().strip().lower()
        found = None
        for s in students:
            if key == str(s["number"]).lower() or key in s["name"].lower():
                found = s
                break
        if found:
            self.show_student(found)
        else:
            messagebox.showinfo("Not Found", "No student found with that name or number.")

    def show_student(self, s):
        self.clear_window()
        cw_total = total_coursework(s["coursework"])
        percent = calc_percent(s["coursework"], s["exam"])
        grade = calc_grade(percent)
        info = f"""
Student Name: {s['name']}
Student Number: {s['number']}
Coursework Total: {cw_total}
Exam Mark: {s['exam']}
Overall Percentage: {percent}%
Grade: {grade}
"""
        tk.Label(self.root, text=info, bg="white", font=self.font_text, justify="left").pack(pady=20)
        tk.Button(self.root, text="Back to Menu", command=self.main_menu,
                  font=self.font_text, bg="gray85", fg="black").pack(pady=10)

    def show_highest(self):
        top = max(students, key=lambda x: calc_percent(x["coursework"], x["exam"]))
        self.show_student(top)

    def show_lowest(self):
        low = min(students, key=lambda x: calc_percent(x["coursework"], x["exam"]))
        self.show_student(low)

#runs the app
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()
