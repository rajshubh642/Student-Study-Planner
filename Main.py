import csv

# ACTIVITY 6:- OBJECT MODELING

class User:
    def __init__(self, name):
        self.name = name

class Student(User):
    def __init__(self, name):
        super().__init__(name)
        self.study_sessions = []
        self.test_results = []

class StudySession:
    def __init__(self, date, subject, topic, hours):
        self.date = date
        self.subject = subject
        self.topic = topic
        self.hours = hours

class TestResult:
    def __init__(self, subject, marks, max_marks):
        self.subject = subject
        self.__marks = marks
        self.__max_marks = max_marks

    def percentage(self):
        return (self.__marks / self.__max_marks) * 100

# ACTIVITY 3:- PROBLEM DECOMPOSITION

def add_study_session(student):

    date = input("Enter date: ")
    subject = input("Enter subject: ")
    topic = input("Enter topic: ")

    while True:
        try:
            hours = float(input("Enter study hours: "))

            if hours <= 0:
                print("Hours must be greater than 0.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    session = StudySession(date, subject, topic, hours)
    student.study_sessions.append(session)

    with open("study_sessions.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, subject, topic, hours])

    print("Study session added successfully!")


def view_study_sessions():

    try:
        with open("study_sessions.csv", "r") as file:
            reader = csv.reader(file)

            print("\nSTUDY SESSIONS")
            print("-" * 50)

            found = False

            for row in reader:
                print(row)
                found = True

            if not found:
                print("No study sessions available.")

    except FileNotFoundError:
        print("No study sessions found.")


def add_marks(student):

    subject = input("Enter subject: ")

    while True:
        try:
            marks = float(input("Enter marks obtained: "))
            max_marks = float(input("Enter maximum marks: "))

            if marks < 0 or max_marks <= 0:
                print("Enter valid marks.")

            elif marks > max_marks:
                print("Marks cannot exceed maximum marks.")

            else:
                break

        except ValueError:
            print("Please enter numbers only.")

    result = TestResult(subject, marks, max_marks)
    student.test_results.append(result)

    with open("marks.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([subject, marks, max_marks])

    print("Marks added successfully!")



def load_marks():

    results = []

    try:
        with open("marks.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) != 3:
                    continue

                subject = row[0]
                marks = float(row[1])
                max_marks = float(row[2])

                if max_marks <= 0 or marks < 0 or marks > max_marks:
                    continue

                results.append(
                    TestResult(subject, marks, max_marks)
                )

    except FileNotFoundError:
        pass

    return results


def analyze_performance():

    results = load_marks()

    if not results:
        print("No marks available.")
        return

    total_percentage = 0

    best_subject = ""
    worst_subject = ""

    best_percentage = -1
    worst_percentage = 101

    print("\nPERFORMANCE ANALYSIS")
    print("-" * 50)

    for result in results:

        percentage = result.percentage()

        print(result.subject, ":", round(percentage, 2), "%")

        total_percentage += percentage

        if percentage > best_percentage:
            best_percentage = percentage
            best_subject = result.subject

        if percentage < worst_percentage:
            worst_percentage = percentage
            worst_subject = result.subject

    average = total_percentage / len(results)

    print("\nAverage:", round(average, 2), "%")
    print("Best Subject:", best_subject)
    print("Weakest Subject:", worst_subject)


# ACTIVITY 5:- DECISION TREE

def recommendations():

    results = load_marks()

    if not results:
        print("No marks data found.")
        return

    print("\nSTUDY RECOMMENDATIONS")
    print("-" * 50)

    for result in results:

        percentage = result.percentage()

        if percentage < 50:
            print(result.subject,
                  ": High priority - study more.")

        elif percentage < 70:
            print(result.subject,
                  ": Medium priority - needs improvement.")

        else:
            print(result.subject,
                  ": Good performance - maintain consistency.")


# REPORT GENERATION

def generate_report():

    results = load_marks()

    with open("student_report.txt", "w") as file:

        file.write("STUDENT STUDY PLANNER REPORT\n")
        file.write("=" * 40 + "\n")

        file.write("\nPERFORMANCE DETAILS\n")

        if not results:
            file.write("No marks available.\n")

        else:
            total = 0

            for result in results:

                percentage = result.percentage()
                total += percentage

                file.write(
                    result.subject + " : " +
                    str(round(percentage, 2)) + "%\n"
                )

            average = total / len(results)

            file.write(
                "\nAverage Percentage: " +
                str(round(average, 2)) + "%\n"
            )

            best = max(results, key=lambda x: x.percentage())
            worst = min(results, key=lambda x: x.percentage())

            file.write("Best Subject: " + best.subject + "\n")
            file.write("Weakest Subject: " + worst.subject + "\n")

        file.write("\nSTUDY SESSIONS\n")

        try:
            with open("study_sessions.csv", "r") as session_file:
                reader = csv.reader(session_file)

                for row in reader:
                    file.write(", ".join(row) + "\n")

        except FileNotFoundError:
            file.write("No study sessions available.\n")

    print("Student report generated successfully!")


# MAIN MENU

def main():

    name = input("Enter student name: ")
    student = Student(name)

    while True:

        print("\n====================================")
        print(" STUDENT STUDY PLANNER")
        print("====================================")

        print("Welcome,", student.name)

        print("1. Add Study Session")
        print("2. View Study Sessions")
        print("3. Add Test Marks")
        print("4. Analyze Performance")
        print("5. Get Recommendations")
        print("6. Generate Student Report")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_study_session(student)

        elif choice == "2":
            view_study_sessions()

        elif choice == "3":
            add_marks(student)

        elif choice == "4":
            analyze_performance()

        elif choice == "5":
            recommendations()

        elif choice == "6":
            generate_report()

        elif choice == "7":
            print("Thank you for using Student Study Planner!")
            break

        else:
            print("Invalid choice. Please try again.")


main()
