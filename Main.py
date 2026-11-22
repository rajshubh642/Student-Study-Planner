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


def analyze_performance():

    try:
        with open("marks.csv", "r") as file:

            reader = csv.reader(file)

            total_percentage = 0
            count = 0

            best_subject = ""
            best_percentage = -1

            worst_subject = ""
            worst_percentage = 101

            print("\nPERFORMANCE ANALYSIS")
            print("-" * 50)

            for row in reader:

                subject = row[0]
                marks = float(row[1])
                max_marks = float(row[2])

                percentage = (marks / max_marks) * 100

                print(subject, ":", round(percentage, 2), "%")

                total_percentage += percentage
                count += 1

                if percentage > best_percentage:
                    best_percentage = percentage
                    best_subject = subject

                if percentage < worst_percentage:
                    worst_percentage = percentage
                    worst_subject = subject

            if count > 0:

                average = total_percentage / count

                print("\nAverage:", round(average, 2), "%")
                print("Best Subject:", best_subject)
                print("Weakest Subject:", worst_subject)

            else:
                print("No marks available.")

    except FileNotFoundError:
        print("No marks file found.")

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
