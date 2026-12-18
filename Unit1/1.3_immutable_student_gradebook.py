# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question Number: 1.3


def letter_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"


def read_student(index):
    print(f"\nStudent {index}")
    roll_no = input("Roll number: ").strip() or f"RU{index:03d}"
    name = input("Student name: ").strip() or ["Aarav", "Diya", "Kabir", "Meera"][((index - 1) % 4)]
    marks = []
    for subject in range(1, 5):
        while True:
            raw = input(f"Marks in subject {subject} (0-100): ").strip()
            if not raw:
                sample = [86, 91, 78, 88] if index == 1 else [72, 68, 81, 75] if index == 2 else [95, 93, 97, 96] if index == 3 else [55, 62, 58, 70]
                mark = sample[subject - 1]
            else:
                try:
                    mark = float(raw)
                except ValueError:
                    print("Please enter a numeric mark.")
                    continue
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            print("Marks must be between 0 and 100.")
    # Store each student as (roll_no, name, (m1, m2, m3, m4)).
    return (roll_no, name, tuple(marks))


def main():
    print("IMMUTABLE STUDENT GRADEBOOK ANALYTICS")
    raw_n = input("Number of students (press Enter for 4): ").strip()
    try:
        n = int(raw_n) if raw_n else 4
        if n <= 0:
            raise ValueError
    except ValueError:
        print("Invalid count. Using 4 students.")
        n = 4

    students = tuple(read_student(i) for i in range(1, n + 1))
    results = []
    subject_totals = [0.0] * 4
    passing_all = 0

    print("\n--- STUDENT RESULT ---")
    print(f"{'Roll No':<12}{'Name':<16}{'Total':>8}{'Percent':>11}{'Grade':>8}")
    print("-" * 55)
    for roll_no, name, marks in students:  # tuple unpacking
        total = sum(marks)
        percentage = total / 400 * 100
        grade = letter_grade(percentage)
        results.append((name, percentage, grade))
        for i, mark in enumerate(marks):
            subject_totals[i] += mark
        if all(mark >= 40 for mark in marks):
            passing_all += 1
        print(f"{roll_no:<12}{name:<16}{total:>8.1f}{percentage:>10.2f}%{grade:>8}")

    topper = max(results, key=lambda item: item[1])
    lowest = min(results, key=lambda item: item[1])
    averages = tuple(total / n for total in subject_totals)
    ranked_names = tuple(name for name, _, _ in sorted(results, key=lambda item: item[1], reverse=True))

    print("\n--- CLASS ANALYTICS ---")
    print(f"Class topper: {topper[0]} ({topper[1]:.2f}%)")
    print(f"Lowest scorer: {lowest[0]} ({lowest[1]:.2f}%)")
    print("Subject-wise averages:", ", ".join(f"S{i + 1}={avg:.2f}" for i, avg in enumerate(averages)))
    print(f"Students passing all subjects (minimum 40 each): {passing_all}/{n}")
    print("Ranked tuple of names:", ranked_names)
    print("\nNested tuple data:")
    print(students)


if __name__ == "__main__":
    main()
