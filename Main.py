import csv
def add_study_session():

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

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("No study sessions found.")

def add_marks():

    subject = input("Enter subject: ")

    while True:
        try:
            marks = float(input("Enter marks obtained: "))
            max_marks = float(input("Enter maximum marks: "))

            if marks < 0 or max_marks <= 0:
                print("Enter valid marks.")
            elif marks > max_marks:
                print("Marks cannot be greater than maximum marks.")
            else:
                break

        except ValueError:
            print("Please enter numbers only.")

    with open("marks.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([subject, marks, max_marks])

    print("Marks added successfully!")