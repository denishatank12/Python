import csv
import os
import time
import hashlib

class Student:
    def __init__(self, email, first_name, last_name, course_id="", grade="", marks=0):
        self.email_address = email
        self.first_name = first_name
        self.last_name = last_name
        self.course_id = course_id
        self.grade = grade
        self.marks = marks
    
    def display_records(self):
        print(f"\nEmail: {self.email_address}\nName: {self.first_name} {self.last_name}\nCourse: {self.course_id}\nGrade: {self.grade}\nMarks: {self.marks}")

class StudentManager:
    def __init__(self, filename='students.csv'):
        self.filename = filename
        self.students_dict = {}
        self.load_students()
    
    def load_students(self):
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='') as f:
                csv.DictWriter(f, fieldnames=['email_address', 'first_name', 'last_name', 'course_id', 'grade', 'marks']).writeheader()
            return
        self.students_dict = {}
        with open(self.filename, 'r') as f:
            for row in csv.DictReader(f):
                s = Student(row['email_address'], row['first_name'], row['last_name'], row['course_id'], row['grade'], int(row['marks'] or 0))
                self.students_dict[s.email_address] = s
    
    def save_students(self):
        with open(self.filename, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['email_address', 'first_name', 'last_name', 'course_id', 'grade', 'marks'])
            w.writeheader()
            for s in self.students_dict.values():
                w.writerow({'email_address': s.email_address, 'first_name': s.first_name, 'last_name': s.last_name, 'course_id': s.course_id, 'grade': s.grade, 'marks': s.marks})
    
    def add_new_student(self, student):
        if student.email_address in self.students_dict:
            return print(f"Error: {student.email_address} exists!")
        self.students_dict[student.email_address] = student
        self.save_students()
        print(f"Added {student.first_name} {student.last_name}!")
    
    def delete_student(self, email):
        if email not in self.students_dict:
            return print(f"Error: {email} not found!")
        s = self.students_dict.pop(email)
        self.save_students()
        print(f"Deleted {s.first_name} {s.last_name}!")
    
    def update_student_record(self, email, **kwargs):
        if email not in self.students_dict:
            return print(f"Error: {email} not found!")
        s = self.students_dict[email]
        for k, v in kwargs.items():
            setattr(s, k, v)
        self.save_students()
        print(f"Updated {s.first_name} {s.last_name}!")
    
    def search_student(self, email):
        return self.students_dict.get(email)
    
    def get_students_list(self):
        return list(self.students_dict.values())
    
    def sort_by_name(self, reverse=False):
        return sorted(self.get_students_list(), key=lambda s: (s.first_name, s.last_name), reverse=reverse)
    
    def sort_by_marks(self, reverse=False):
        return sorted(self.get_students_list(), key=lambda s: s.marks, reverse=reverse)
    
    def display_all_students(self):
        if not self.students_dict:
            return print("No students!")
        print(f"\n{'='*80}\n{'Email':<25} {'Name':<25} {'Course':<10} {'Grade':<5} {'Marks':<5}\n{'='*80}")
        for s in self.students_dict.values():
            print(f"{s.email_address:<25} {s.first_name + ' ' + s.last_name:<25} {s.course_id:<10} {s.grade:<5} {s.marks:<5}")
        print("="*80)
    
    def calculate_average_marks(self, course_id=None):
        students = [s for s in self.students_dict.values() if not course_id or s.course_id == course_id]
        return sum(s.marks for s in students) / len(students) if students else 0
    
    def calculate_median_marks(self, course_id=None):
        students = [s for s in self.students_dict.values() if not course_id or s.course_id == course_id]
        if not students:
            return 0
        marks = sorted([s.marks for s in students])
        n = len(marks)
        return (marks[n//2-1] + marks[n//2]) / 2 if n % 2 == 0 else marks[n//2]

class Course:
    def __init__(self, course_id, course_name, description=""):
        self.course_id = course_id
        self.course_name = course_name
        self.description = description
    
    def display_course(self):
        print(f"\nCourse ID: {self.course_id}\nName: {self.course_name}\nDescription: {self.description}")

class CourseManager:
    def __init__(self, filename='courses.csv'):
        self.filename = filename
        self.courses_dict = {}
        self.load_courses()
    
    def load_courses(self):
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='') as f:
                csv.DictWriter(f, fieldnames=['course_id', 'course_name', 'description']).writeheader()
            return
        self.courses_dict = {}
        with open(self.filename, 'r') as f:
            for row in csv.DictReader(f):
                c = Course(row['course_id'], row['course_name'], row['description'])
                self.courses_dict[c.course_id] = c
    
    def save_courses(self):
        with open(self.filename, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['course_id', 'course_name', 'description'])
            w.writeheader()
            for c in self.courses_dict.values():
                w.writerow({'course_id': c.course_id, 'course_name': c.course_name, 'description': c.description})
    
    def add_new_course(self, course):
        if course.course_id in self.courses_dict:
            return print(f"Error: {course.course_id} exists!")
        self.courses_dict[course.course_id] = course
        self.save_courses()
        print(f"Added {course.course_name}!")
    
    def delete_course(self, course_id):
        if course_id not in self.courses_dict:
            return print(f"Error: {course_id} not found!")
        c = self.courses_dict.pop(course_id)
        self.save_courses()
        print(f"Deleted {c.course_name}!")
    
    def update_course(self, course_id, **kwargs):
        if course_id not in self.courses_dict:
            return print(f"Error: {course_id} not found!")
        c = self.courses_dict[course_id]
        for k, v in kwargs.items():
            setattr(c, k, v)
        self.save_courses()
        print(f"Updated {c.course_name}!")
    
    def search_course(self, course_id):
        return self.courses_dict.get(course_id)
    
    def display_all_courses(self):
        if not self.courses_dict:
            return print("No courses!")
        print(f"\n{'='*80}\n{'Course ID':<15} {'Course Name':<30} {'Description':<35}\n{'='*80}")
        for c in self.courses_dict.values():
            desc = c.description[:32] + "..." if len(c.description) > 35 else c.description
            print(f"{c.course_id:<15} {c.course_name:<30} {desc:<35}")
        print("="*80)

class Professor:
    def __init__(self, email, name, rank, course_id):
        self.email_address = email
        self.name = name
        self.rank = rank
        self.course_id = course_id
    
    def display_details(self):
        print(f"\nEmail: {self.email_address}\nName: {self.name}\nRank: {self.rank}\nCourse: {self.course_id}")

class ProfessorManager:
    def __init__(self, filename='professors.csv'):
        self.filename = filename
        self.professors_dict = {}
        self.load_professors()
    
    def load_professors(self):
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='') as f:
                csv.DictWriter(f, fieldnames=['email_address', 'name', 'rank', 'course_id']).writeheader()
            return
        self.professors_dict = {}
        with open(self.filename, 'r') as f:
            for row in csv.DictReader(f):
                p = Professor(row['email_address'], row['name'], row['rank'], row['course_id'])
                self.professors_dict[p.email_address] = p
    
    def save_professors(self):
        with open(self.filename, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['email_address', 'name', 'rank', 'course_id'])
            w.writeheader()
            for p in self.professors_dict.values():
                w.writerow({'email_address': p.email_address, 'name': p.name, 'rank': p.rank, 'course_id': p.course_id})
    
    def add_new_professor(self, professor):
        if professor.email_address in self.professors_dict:
            print(f"Error: {professor.email_address} exists!")
            return False
        self.professors_dict[professor.email_address] = professor
        self.save_professors()
        print(f"Added {professor.name}!")
        return True
    
    def delete_professor(self, email):
        if email not in self.professors_dict:
            return print(f"Error: {email} not found!")
        p = self.professors_dict.pop(email)
        self.save_professors()
        print(f"Deleted {p.name}!")
    
    def modify_professor_details(self, email, **kwargs):
        if email not in self.professors_dict:
            return print(f"Error: {email} not found!")
        p = self.professors_dict[email]
        for k, v in kwargs.items():
            setattr(p, k, v)
        self.save_professors()
        print(f"Updated {p.name}!")
    
    def search_professor(self, email):
        return self.professors_dict.get(email)
    
    def show_course_details_by_professor(self, email):
        p = self.search_professor(email)
        if p:
            print(f"\nProfessor: {p.name}\nTeaching: {p.course_id}")
            return p.course_id
        print(f"Error: {email} not found!")
        return None
    
    def display_all_professors(self):
        if not self.professors_dict:
            return print("No professors!")
        print(f"\n{'='*80}\n{'Email':<30} {'Name':<25} {'Rank':<15} {'Course':<10}\n{'='*80}")
        for p in self.professors_dict.values():
            print(f"{p.email_address:<30} {p.name:<25} {p.rank:<15} {p.course_id:<10}")
        print("="*80)


class Grades:
    def __init__(self):
        self.grade_system = {'A': (90, 100), 'B': (80, 89), 'C': (70, 79), 'D': (60, 69), 'F': (0, 59)}
    
    def calculate_grade(self, marks):
        marks = int(marks)
        for grade, (min_m, max_m) in self.grade_system.items():
            if min_m <= marks <= max_m:
                return grade
        return 'F'
    
    def display_grade_report(self, student_manager, course_id=None):
        students = [s for s in student_manager.students_dict.values() if not course_id or s.course_id == course_id]
        print(f"\n{'='*80}\nGrade Report{' for ' + course_id if course_id else ''}\n{'='*80}")
        print(f"{'Email':<25} {'Name':<25} {'Marks':<10} {'Grade':<10}\n{'='*80}")
        for s in students:
            print(f"{s.email_address:<25} {s.first_name + ' ' + s.last_name:<25} {s.marks:<10} {s.grade:<10}")
        print("="*80)
        if students:
            avg = sum(s.marks for s in students) / len(students)
            marks_list = sorted([s.marks for s in students])
            n = len(marks_list)
            median = (marks_list[n//2-1] + marks_list[n//2]) / 2 if n % 2 == 0 else marks_list[n//2]
            print(f"\nAverage: {avg:.2f}, Median: {median}")
    
    def display_grade_system(self):
        print(f"\n{'='*40}\nGrading System\n{'='*40}\n{'Grade':<10} {'Marks Range':<20}\n{'='*40}")
        for grade, (min_m, max_m) in sorted(self.grade_system.items()):
            print(f"{grade:<10} {min_m}-{max_m}")
        print("="*40)


class LoginUser:
    def __init__(self, email_id, password, role="student"):
        self.email_id = email_id
        self.password = password
        self.role = role
    
    def encrypt_password(self, password):
        return hashlib.sha256(password.encode('utf-8')).hexdigest()
    
    def verify_password(self, input_password, stored_hash):
        return self.encrypt_password(input_password) == stored_hash

class LoginManager:
    def __init__(self, filename='login.csv'):
        self.filename = filename
        self.users = []
        self.current_user = None
        self.load_users()
    
    def load_users(self):
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='') as f:
                csv.DictWriter(f, fieldnames=['email_id', 'password', 'role']).writeheader()
            return
        self.users = []
        with open(self.filename, 'r') as f:
            for row in csv.DictReader(f):
                user = LoginUser(row['email_id'], row['password'], row['role'])
                user._is_hashed = True
                self.users.append(user)
    
    def save_users(self):
        with open(self.filename, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['email_id', 'password', 'role'])
            w.writeheader()
            for user in self.users:
                if hasattr(user, '_is_hashed') and user._is_hashed:
                    w.writerow({'email_id': user.email_id, 'password': user.password, 'role': user.role})
                else:
                    w.writerow({'email_id': user.email_id, 'password': user.encrypt_password(user.password), 'role': user.role})
    
    def register(self, email_id, password, role="student"):
        for user in self.users:
            if user.email_id == email_id:
                print(f"Error: {email_id} exists!")
                return False
        self.users.append(LoginUser(email_id, password, role))
        self.save_users()
        print(f"User {email_id} registered!")
        return True
    
    def login(self, email_id, password):
        for user in self.users:
            if user.email_id == email_id:
                if hasattr(user, '_is_hashed') and user._is_hashed:
                    if user.verify_password(password, user.password):
                        self.current_user = user
                        print(f"\nWelcome, {email_id}!\nRole: {user.role}")
                        return True
                elif user.password == password:
                    self.current_user = user
                    print(f"\nWelcome, {email_id}!\nRole: {user.role}")
                    return True
        print("Error: Invalid email or password!")
        return False
    
    def logout(self):
        if self.current_user:
            print(f"User {self.current_user.email_id} logged out!")
            self.current_user = None
        else:
            print("No user logged in!")
    
    def is_logged_in(self):
        return self.current_user is not None
    
    def get_current_role(self):
        return self.current_user.role if self.current_user else None


class CheckMyGradeApp:
    def __init__(self):
        self.student_manager = StudentManager()
        self.course_manager = CourseManager()
        self.professor_manager = ProfessorManager()
        self.login_manager = LoginManager()
        self.grades = Grades()
    
    def menu(self, title, options):
        print(f"\n{'='*60}\n{title:^60}\n{'='*60}")
        for i, opt in enumerate(options, 1):
            print(f"{i}. {opt}")
        print("="*60)
        return input("Enter your choice: ")
    
    def add_student(self):
        email = input("Email: ")
        first = input("First name: ")
        last = input("Last name: ")
        course = input("Course ID: ")
        marks = int(input("Marks: "))
        grade = self.grades.calculate_grade(marks)
        self.student_manager.add_new_student(Student(email, first, last, course, grade, marks))
    
    def update_student(self):
        email = input("Student email: ")
        student = self.student_manager.search_student(email)
        if not student:
            return print("Not found!")
        student.display_records()
        first = input(f"First [{student.first_name}]: ") or student.first_name
        last = input(f"Last [{student.last_name}]: ") or student.last_name
        course = input(f"Course [{student.course_id}]: ") or student.course_id
        marks_input = input(f"Marks [{student.marks}]: ")
        if marks_input:
            marks = int(marks_input)
            grade = self.grades.calculate_grade(marks)
            self.student_manager.update_student_record(email, first_name=first, last_name=last, course_id=course, marks=marks, grade=grade)
        else:
            self.student_manager.update_student_record(email, first_name=first, last_name=last, course_id=course)
    
    def delete_student(self):
        email = input("Student email: ")
        if input(f"Delete {email}? (yes/no): ").lower() == 'yes':
            self.student_manager.delete_student(email)
    
    def sort_students(self):
        choice = self.menu("Sort Students", ["Name (Asc)", "Name (Desc)", "Marks (Asc)", "Marks (Desc)"])
        start = time.time()
        if choice == '1': self.student_manager.sort_by_name(False)
        elif choice == '2': self.student_manager.sort_by_name(True)
        elif choice == '3': self.student_manager.sort_by_marks(False)
        elif choice == '4': self.student_manager.sort_by_marks(True)
        else: return print("Invalid!")
        self.student_manager.display_all_students()
        print(f"\nTime: {(time.time() - start)*1000:.4f} ms")
    
    def manage_students(self):
        while True:
            choice = self.menu("Manage Students", ["Add", "View All", "Update", "Delete", "Sort", "Back"])
            if choice == '1': self.add_student()
            elif choice == '2': self.student_manager.display_all_students()
            elif choice == '3': self.update_student()
            elif choice == '4': self.delete_student()
            elif choice == '5': self.sort_students()
            elif choice == '6': break
            else: print("Invalid!")
    
    def add_course(self):
        self.course_manager.add_new_course(Course(input("Course ID: "), input("Name: "), input("Description: ")))
    
    def update_course(self):
        cid = input("Course ID: ")
        course = self.course_manager.search_course(cid)
        if not course: return print("Not found!")
        course.display_course()
        name = input(f"Name [{course.course_name}]: ") or course.course_name
        desc = input(f"Desc [{course.description}]: ") or course.description
        self.course_manager.update_course(cid, course_name=name, description=desc)
    
    def manage_courses(self):
        while True:
            choice = self.menu("Manage Courses", ["Add", "View All", "Update", "Delete", "Back"])
            if choice == '1': self.add_course()
            elif choice == '2': self.course_manager.display_all_courses()
            elif choice == '3': self.update_course()
            elif choice == '4':
                cid = input("Course ID: ")
                if input(f"Delete {cid}? (yes/no): ").lower() == 'yes':
                    self.course_manager.delete_course(cid)
            elif choice == '5': break
            else: print("Invalid!")
    
    def add_professor(self):
        email = input("Email: ")
        prof = Professor(email, input("Name: "), input("Rank: "), input("Course ID: "))
        if self.professor_manager.add_new_professor(prof):
            self.login_manager.register(email, "password123", "professor")
            print("Default password: password123")
    
    def update_professor(self):
        email = input("Professor email: ")
        prof = self.professor_manager.search_professor(email)
        if not prof: return print("Not found!")
        prof.display_details()
        name = input(f"Name [{prof.name}]: ") or prof.name
        rank = input(f"Rank [{prof.rank}]: ") or prof.rank
        course = input(f"Course [{prof.course_id}]: ") or prof.course_id
        self.professor_manager.modify_professor_details(email, name=name, rank=rank, course_id=course)
    
    def manage_professors(self):
        while True:
            choice = self.menu("Manage Professors", ["Add", "View All", "Update", "Delete", "Back"])
            if choice == '1': self.add_professor()
            elif choice == '2': self.professor_manager.display_all_professors()
            elif choice == '3': self.update_professor()
            elif choice == '4':
                email = input("Professor email: ")
                if input(f"Delete {email}? (yes/no): ").lower() == 'yes':
                    self.professor_manager.delete_professor(email)
            elif choice == '5': break
            else: print("Invalid!")
    
    def view_reports(self):
        while True:
            choice = self.menu("View Reports", ["All Students", "By Course", "By Professor", "Statistics", "Back"])
            if choice == '1': self.grades.display_grade_report(self.student_manager)
            elif choice == '2': self.grades.display_grade_report(self.student_manager, input("Course ID: "))
            elif choice == '3':
                cid = self.professor_manager.show_course_details_by_professor(input("Professor email: "))
                if cid:
                    students = [s for s in self.student_manager.get_students_list() if s.course_id == cid]
                    if students:
                        for s in students: s.display_records()
                    else:
                        print(f"No students in {cid}")
            elif choice == '4':
                cid = input("Course ID (Enter for all): ")
                avg = self.student_manager.calculate_average_marks(cid if cid else None)
                med = self.student_manager.calculate_median_marks(cid if cid else None)
                print(f"\nAvg: {avg:.2f}, Median: {med:.2f}")
            elif choice == '5': break
            else: print("Invalid!")
    
    def search_records(self):
        choice = self.menu("Search Records", ["Student", "Course", "Professor"])
        start = time.time()
        if choice == '1':
            s = self.student_manager.search_student(input("Email: "))
            s.display_records() if s else print("Not found!")
        elif choice == '2':
            c = self.course_manager.search_course(input("Course ID: "))
            c.display_course() if c else print("Not found!")
        elif choice == '3':
            p = self.professor_manager.search_professor(input("Email: "))
            p.display_details() if p else print("Not found!")
        else: return print("Invalid!")
        print(f"\nTime: {(time.time() - start)*1000:.4f} ms")
    
    def run(self):
        print("\n" + "="*60 + "\nWelcome to CheckMyGrade!\n" + "="*60)
        while True:
            if not self.login_manager.is_logged_in():
                choice = self.menu("CheckMyGrade Application", ["Login", "Register", "Exit"])
                if choice == '1':
                    self.login_manager.login(input("Email: "), input("Password: "))
                elif choice == '2':
                    self.login_manager.register(input("Email: "), input("Password: "), input("Role (student/professor): "))
                elif choice == '3':
                    print("Goodbye!")
                    break
                else:
                    print("Invalid!")
            else:
                role = self.login_manager.get_current_role()
                if role == "student":
                    choice = self.menu("Student Menu", ["Check Grades", "View Courses", "Grade System", "Logout"])
                    if choice == '1':
                        s = self.student_manager.search_student(self.login_manager.current_user.email_id)
                        s.display_records() if s else print("No grades found!")
                    elif choice == '2': self.course_manager.display_all_courses()
                    elif choice == '3': self.grades.display_grade_system()
                    elif choice == '4': self.login_manager.logout()
                    else: print("Invalid!")
                elif role == "professor":
                    choice = self.menu("Admin Menu", ["Manage Students", "Manage Courses", "Manage Professors", "View Reports", "Search Records", "Logout"])
                    if choice == '1': self.manage_students()
                    elif choice == '2': self.manage_courses()
                    elif choice == '3': self.manage_professors()
                    elif choice == '4': self.view_reports()
                    elif choice == '5': self.search_records()
                    elif choice == '6': self.login_manager.logout()
                    else: print("Invalid!")

def create_sample_data():
    """Create sample data for testing"""
    print("Creating sample data...")
    
    sm = StudentManager()
    cm = CourseManager()
    pm = ProfessorManager()
    lm = LoginManager()
    
    # Create courses
    courses = [
        Course("DATA200", "Data Science Fundamentals", "Introduction to Data Science and Python"),
        Course("DATA201", "Statistics for Data Science", "Statistical methods and analysis"),
        Course("DATA202", "Machine Learning", "Introduction to ML algorithms"),
        Course("CS101", "Introduction to Programming", "Basic programming concepts"),
    ]
    for c in courses:
        cm.add_new_course(c)
    
    # Create professors
    profs = [
        Professor("paramdeep@sjsu.edu", "Dr. Paramdeep Saini", "Professor", "DATA200"),
        Professor("john.smith@sjsu.edu", "Dr. John Smith", "Associate Professor", "DATA201"),
        Professor("jane.doe@sjsu.edu", "Dr. Jane Doe", "Assistant Professor", "DATA202"),
    ]
    for p in profs:
        pm.add_new_professor(p)
        lm.register(p.email_address, "prof123", "professor")
    
    # Create students
    students = [
        Student("sam@sjsu.edu", "Sam", "Carpenter", "DATA200", "A", 96),
        Student("alice.johnson@sjsu.edu", "Alice", "Johnson", "DATA200", "B", 87),
        Student("bob.smith@sjsu.edu", "Bob", "Smith", "DATA200", "A", 92),
        Student("charlie.brown@sjsu.edu", "Charlie", "Brown", "DATA201", "B", 85),
        Student("diana.prince@sjsu.edu", "Diana", "Prince", "DATA201", "A", 94),
        Student("ethan.hunt@sjsu.edu", "Ethan", "Hunt", "DATA202", "C", 78),
        Student("fiona.gallagher@sjsu.edu", "Fiona", "Gallagher", "DATA202", "A", 91),
        Student("george.washington@sjsu.edu", "George", "Washington", "CS101", "B", 83),
        Student("hannah.montana@sjsu.edu", "Hannah", "Montana", "CS101", "A", 95),
        Student("ivan.drago@sjsu.edu", "Ivan", "Drago", "DATA200", "C", 79),
    ]
    for s in students:
        sm.add_new_student(s)
        lm.register(s.email_address, "student123", "student")
    

    print("Sample Data Created!")

    print("\nDefault Login Credentials:")

    print("Professors:")
    print("  Email: paramdeep@sjsu.edu | Password: prof123")
    print("\nStudents:")
    print("  Email: sam@sjsu.edu | Password: student123")
    print("  (All students use password: student123)")


if __name__ == "__main__":

    if not os.path.exists('students.csv') or not os.path.exists('login.csv'):
        print("\n First time setup - Creating sample data...")
        create_sample_data()
        print("\n Setup complete! Starting application...\n")
    
    CheckMyGradeApp().run()