# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question Number: 5.2

import pandas as pd
import matplotlib
matplotlib.use("Agg")  # allows chart creation without a display
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def grade_from_percentage(value):
    if value >= 90:
        return "A"
    if value >= 80:
        return "B"
    if value >= 70:
        return "C"
    if value >= 60:
        return "D"
    return "F"


def build_student_data():
    names = [
        "Aarav", "Diya", "Kabir", "Meera", "Vivaan", "Anaya", "Ishaan", "Sara", "Reyansh", "Myra",
        "Advik", "Aadhya", "Krish", "Ira", "Rohan", "Kiara", "Arnav", "Saanvi", "Dev", "Pari",
    ]
    rng = np.random.default_rng(11679)
    rows = []
    for index, name in enumerate(names):
        section = "3A" if index % 2 == 0 else "3B"
        marks = rng.integers(48, 100, size=5)
        rows.append({
            "Student": name,
            "Section": section,
            "Python": int(marks[0]),
            "Mathematics": int(marks[1]),
            "Statistics": int(marks[2]),
            "DBMS": int(marks[3]),
            "Communication": int(marks[4]),
        })
    return pd.DataFrame(rows)


def main():
    df = build_student_data()
    subjects = ["Python", "Mathematics", "Statistics", "DBMS", "Communication"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(subjects) * 100) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(grade_from_percentage)
    df.to_csv(BASE_DIR / "student_performance.csv", index=False)

    overall_averages = df[subjects].mean().round(2)
    section_averages = df.groupby("Section")[subjects].mean()
    grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
    grade_percentages = grade_counts / len(df) * 100

    # (a) Grouped bar chart: subject averages compared across two sections.
    fig, ax = plt.subplots(figsize=(10, 6))
    x = np.arange(len(subjects))
    width = 0.36
    for position, section in enumerate(sorted(section_averages.index)):
        values = section_averages.loc[section, subjects].to_numpy()
        bars = ax.bar(x + (position - 0.5) * width, values, width, label=f"Section {section}")
        ax.bar_label(bars, fmt="%.1f", padding=2, fontsize=8)
    ax.set_title("Average Subject Marks by Section")
    ax.set_xlabel("Subjects")
    ax.set_ylabel("Average Marks (out of 100)")
    ax.set_xticks(x, subjects, rotation=12)
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / "subject_average_bar_chart.png", dpi=300)
    plt.close(fig)

    # (b) Grade distribution pie chart with the largest slice exploded.
    largest_index = int(np.argmax(grade_counts.to_numpy()))
    explode = [0.12 if i == largest_index else 0 for i in range(len(grade_counts))]
    fig, ax = plt.subplots(figsize=(8, 7))
    ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", startangle=90,
           explode=explode, shadow=False)
    ax.set_title("Student Grade Distribution")
    ax.legend(grade_counts.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "grade_distribution_pie_chart.png", dpi=300)
    plt.close(fig)

    # (c) Histogram of overall student percentages.
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", alpha=0.8, label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Overall Percentage")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / "percentage_histogram.png", dpi=300)
    plt.close(fig)

    summary = [
        "MULTI-CHART STUDENT PERFORMANCE REPORT",
        f"Number of students: {len(df)}",
        "Subject averages: " + str(overall_averages.to_dict()),
        "Grade counts: " + str(grade_counts.to_dict()),
        f"Class average percentage: {df['Percentage'].mean():.2f}%",
        "Top student: " + str(df.loc[df["Percentage"].idxmax(), "Student"]),
        "Charts saved: subject_average_bar_chart.png, grade_distribution_pie_chart.png, percentage_histogram.png",
    ]
    (BASE_DIR / "student_performance_summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")

    print(df.to_string(index=False))
    print("\n".join(summary))
    print("Generated three 300-DPI chart images in the Unit_5 folder.")


if __name__ == "__main__":
    main()
