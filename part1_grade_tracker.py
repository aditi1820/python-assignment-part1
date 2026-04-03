# Student Grade Tracker

# Raw student data
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

# loop through each student
for student in raw_students:
    # clean name
    student_name = student["name"].strip().title()
    
    # convert roll number from string to int
    roll_no = int(student["roll"])
    
    # convert marks string to list of integers
    marks_list = [int(x) for x in student["marks_str"].split(", ")]
    # check if name is valid (only alphabets)
    is_valid = all(word.isalpha() for word in student_name.split())
    
    if is_valid:
        print("✓ Valid name")
    else:
        print("✗ Invalid name")

    # print formatted student profile
    print("=" * 35)
    print(f"Student : {student_name}")
    print(f"Roll No : {roll_no}")
    print(f"Marks   : {marks_list}")
    print("=" * 35)
    print()

for student in raw_students:
    if int(student["roll"]) == 103:
        name = student["name"].strip().title()
        
        print("\nSpecial Output:")
        print(name.upper())
        print(name.lower())

# Task 2: Marks Analysis
# analysing marks and assigning grades for each subject
print("\n--- Subject-wise Performance ---")
student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

for i in range(len(subjects)):
    subject = subjects[i]
    mark = marks[i]
    
    # grade logic
    if mark >= 90:
        grade = "A+"
    elif mark >= 80:
        grade = "A"
    elif mark >= 70:
        grade = "B"
    elif mark >= 60:
        grade = "C"
    else:
        grade = "F"
    
    print(f"{subject} : {mark} → {grade}")

total_marks = sum(marks)
average_marks = round(total_marks / len(marks), 2)

print("\n--- Summary ---")
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)

max_mark = max(marks)
min_mark = min(marks)

max_subject = subjects[marks.index(max_mark)]
min_subject = subjects[marks.index(min_mark)]

print(f"Highest: {max_subject} ({max_mark})")
print(f"Lowest: {min_subject} ({min_mark})")
print()

# adding new subjects using while loop

new_subjects_count = 0


while True:
    subject_input = input("\nEnter subject name (or type 'done' to finish): ")
    
    if subject_input.lower() == "done":
        break
    # ask for marks
    marks_input = input("Enter marks (0-100): ")
    
    try:
        marks_value = int(marks_input)
        
        # check valid range
        if marks_value < 0 or marks_value > 100:
            print("Invalid marks! Enter between 0 and 100.")
            continue
        
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue
    # add new subject and marks to lists
    subjects.append(subject_input)
    marks.append(marks_value)

    new_subjects_count += 1

    print(f"{subject_input} added successfully!")

print(f"\nNew subjects added: {new_subjects_count}")

new_average = round(sum(marks) / len(marks), 2)
print("Updated Average:", new_average)

# Task 3: Class Summary

print("\n--- Class Summary ---")

pass_count = 0
fail_count = 0

topper_name = ""
topper_avg = 0

for student in raw_students:
    name = student["name"].strip().title()
    marks = [int(x) for x in student["marks_str"].split(", ")]
    
    avg = sum(marks) / len(marks)
    
    print(f"{name} → Average: {round(avg, 2)}")

# Task 4: String Operations

print("\n--- String Operations ---")

text = "  python is FUN and python is powerful  "

clean_text = text.strip().lower()

print("Cleaned Text:", clean_text)

count_python = clean_text.count("python")

print("Count of 'python':", count_python)

replaced_text = clean_text.replace("python", "Java")

print("After Replacement:", replaced_text)

words_list = clean_text.split()

print("Words List:", words_list)