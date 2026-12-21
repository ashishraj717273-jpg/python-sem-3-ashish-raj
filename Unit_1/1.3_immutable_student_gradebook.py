# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 1
# Question    : 1.3

student_count_input = input("How many students? ").strip()
while not student_count_input.isdigit() or int(student_count_input) <= 0:
    print("Please enter a positive whole number.")
    student_count_input = input("How many students? ").strip()
student_count = int(student_count_input)

students = ()
used_rolls = ()
for student_number in range(1, student_count + 1):
    print(f"\nStudent {student_number} of {student_count}")
    roll_no = input("  Roll number: ").strip()
    while roll_no == "" or roll_no in used_rolls:
        if roll_no == "":
            print("  Roll number cannot be empty.")
        else:
            print("  That roll number is already used.")
        roll_no = input("  Roll number: ").strip()
    used_rolls = used_rolls + (roll_no,)

    name = input("  Name: ").strip()
    while name == "":
        print("  Name cannot be empty.")
        name = input("  Name: ").strip()

    marks = ()
    for subject_number in range(1, 5):
        mark_input = input(f"  Marks for subject {subject_number} (0-100): ").strip()
        while not mark_input.isdigit() or int(mark_input) > 100:
            print("  Enter a whole number from 0 to 100.")
            mark_input = input(f"  Marks for subject {subject_number} (0-100): ").strip()
        marks = marks + (int(mark_input),)

    students = students + ((roll_no, name, marks),)

pass_mark = 40
results = ()
for roll_no, name, marks in students:
    m1, m2, m3, m4 = marks
    total = m1 + m2 + m3 + m4
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"
    results = results + ((roll_no, name, marks, total, percentage, grade),)

remaining_results = results
ranked_results = ()
while len(remaining_results) > 0:
    best_position = 0
    position = 1
    while position < len(remaining_results):
        current_result = remaining_results[position]
        best_result = remaining_results[best_position]
        if current_result[4] > best_result[4] or (
            current_result[4] == best_result[4]
            and current_result[1].lower() < best_result[1].lower()
        ):
            best_position = position
        position += 1
    best_result = remaining_results[best_position]
    ranked_results = ranked_results + (best_result,)
    remaining_results = (
        remaining_results[:best_position] + remaining_results[best_position + 1:]
    )

print()
print("=" * 96)
print("IMMUTABLE STUDENT GRADEBOOK ANALYTICS".center(96))
print("=" * 96)
print(
    f"{'Rank':<6}{'Roll':<8}{'Name':<24}{'M1':>6}{'M2':>6}"
    f"{'M3':>6}{'M4':>6}{'Total':>8}{'Percent':>10}{'Grade':>8}"
)
print("-" * 96)
rank = 0
for roll_no, name, marks, total, percentage, grade in ranked_results:
    rank += 1
    m1, m2, m3, m4 = marks
    print(
        f"{rank:<6}{roll_no:<8}{name:<24}{m1:>6}{m2:>6}{m3:>6}{m4:>6}"
        f"{total:>8}{percentage:>9.2f}%{grade:>8}"
    )
print("-" * 96)

top_percentage = ranked_results[0][4]
lowest_percentage = ranked_results[-1][4]
topper_names = ()
lowest_names = ()
for roll_no, name, marks, total, percentage, grade in results:
    if percentage == top_percentage:
        topper_names = topper_names + (name,)
    if percentage == lowest_percentage:
        lowest_names = lowest_names + (name,)

print(f"\nClass topper(s)      : {', '.join(topper_names)} ({top_percentage:.2f}%)")
print(f"Lowest scorer(s)     : {', '.join(lowest_names)} ({lowest_percentage:.2f}%)")

subject1_average = 0.0
subject2_average = 0.0
subject3_average = 0.0
subject4_average = 0.0
all_subject_passers = 0
for roll_no, name, marks in students:
    m1, m2, m3, m4 = marks
    subject1_average += m1
    subject2_average += m2
    subject3_average += m3
    subject4_average += m4
    if m1 >= pass_mark and m2 >= pass_mark and m3 >= pass_mark and m4 >= pass_mark:
        all_subject_passers += 1
student_total = len(students)
subject1_average = subject1_average / student_total
subject2_average = subject2_average / student_total
subject3_average = subject3_average / student_total
subject4_average = subject4_average / student_total

print("\nSubject-wise averages:")
print(f"  Subject 1: {subject1_average:.2f}")
print(f"  Subject 2: {subject2_average:.2f}")
print(f"  Subject 3: {subject3_average:.2f}")
print(f"  Subject 4: {subject4_average:.2f}")
print(f"\nStudents passing all four subjects (>= {pass_mark}): {all_subject_passers}")

ranked_names = ()
for roll_no, name, marks, total, percentage, grade in ranked_results:
    ranked_names = ranked_names + (name,)
print(f"Ranked tuple of names: {ranked_names}")
print("=" * 96)
