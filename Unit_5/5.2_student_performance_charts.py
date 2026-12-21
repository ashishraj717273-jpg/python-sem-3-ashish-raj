# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 5
# Question    : 5.2

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

SOURCE_CSV = "student_performance.csv"
BAR_CHART = "subject_averages_bar.png"
PIE_CHART = "grade_distribution_pie.png"
HISTOGRAM = "overall_percentage_histogram.png"
SUMMARY_FILE = "student_performance_summary.txt"

SUBJECTS = ["Math", "Science", "English", "Computer", "History"]
GRADE_ORDER = ["A", "B", "C", "D", "F"]
GRADE_COLORS = {
    "A": "#1f77b4",
    "B": "#2ca02c",
    "C": "#ffbf00",
    "D": "#ff7f0e",
    "F": "#d62728",
}

def grade_for(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"

def load_and_prepare():
    dataframe = pd.read_csv(SOURCE_CSV)
    required = {"Student_ID", "Name", *SUBJECTS}
    missing_columns = required - set(dataframe.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    for subject in SUBJECTS:
        dataframe[subject] = pd.to_numeric(dataframe[subject], errors="coerce")
        if dataframe[subject].isna().any():
            raise ValueError(f"Missing or invalid marks found in column {subject}.")

    dataframe["Total"] = dataframe[SUBJECTS].sum(axis=1)
    dataframe["Percentage"] = (dataframe["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
    dataframe["Grade"] = dataframe["Percentage"].map(grade_for)
    return dataframe

def create_bar_chart(dataframe, averages):
    colors = ["#2457c5", "#2a9d8f", "#e9c46a", "#f4a261", "#e76f51"]
    fig, ax = plt.subplots(figsize=(10, 5.6))
    bars = ax.bar(
        SUBJECTS,
        averages.values,
        color=colors,
        edgecolor="#1c2433",
        linewidth=0.8,
        width=0.62,
    )
    ax.set_title("Average Marks by Subject", fontsize=15, fontweight="bold", pad=14)
    ax.set_xlabel("Subject", fontsize=11)
    ax.set_ylabel("Average marks (out of 100)", fontsize=11)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)
    ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=10, fontweight="bold")
    ax.legend([bars], ["Class average"], loc="upper right", frameon=True)
    fig.tight_layout()
    fig.savefig(BAR_CHART, dpi=220, bbox_inches="tight")
    plt.close(fig)

def create_pie_chart(grade_counts):
    top_grade = grade_counts.idxmax()
    explode = [0.08 if grade == top_grade else 0.0 for grade in grade_counts.index]
    colors = [GRADE_COLORS[grade] for grade in grade_counts.index]

    fig, ax = plt.subplots(figsize=(8.8, 6.2))
    wedges, _texts, autotexts = ax.pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        counterclock=False,
        explode=explode,
        colors=colors,
        shadow=True,
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
    )
    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontweight("bold")
    ax.set_title("Grade Distribution", fontsize=15, fontweight="bold", pad=16)
    ax.axis("equal")
    legend_labels = [
        f"Grade {grade}: {count} student(s)"
        for grade, count in zip(grade_counts.index, grade_counts.values)
    ]
    ax.legend(
        wedges,
        legend_labels,
        title="Grade summary",
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=True,
    )
    fig.tight_layout()
    fig.savefig(PIE_CHART, dpi=220, bbox_inches="tight")
    plt.close(fig)

def create_histogram(dataframe):
    fig, ax = plt.subplots(figsize=(10, 5.6))
    counts, _bins, _patches = ax.hist(
        dataframe["Percentage"],
        bins=10,
        range=(0, 100),
        color="#4c78a8",
        edgecolor="white",
        linewidth=1.2,
        alpha=0.9,
    )
    mean_percentage = dataframe["Percentage"].mean()
    ax.axvline(
        mean_percentage,
        color="#d62728",
        linestyle="--",
        linewidth=2,
        label=f"Class mean: {mean_percentage:.2f}%",
    )
    ax.set_title("Distribution of Overall Percentages", fontsize=15, fontweight="bold", pad=14)
    ax.set_xlabel("Overall percentage", fontsize=11)
    ax.set_ylabel("Number of students", fontsize=11)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, max(counts) * 1.28)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", frameon=True)
    fig.tight_layout()
    fig.savefig(HISTOGRAM, dpi=220, bbox_inches="tight")
    plt.close(fig)

def main():
    dataframe = load_and_prepare()
    averages = dataframe[SUBJECTS].mean().round(2)
    grade_counts = (
        dataframe["Grade"]
        .value_counts()
        .reindex(GRADE_ORDER, fill_value=0)
        .astype(int)
    )
    top_student = dataframe.sort_values(
        ["Percentage", "Name"], ascending=[False, True]
    ).iloc[0]

    create_bar_chart(dataframe, averages)
    create_pie_chart(grade_counts)
    create_histogram(dataframe)

    summary_lines = [
        "=" * 70,
        "STUDENT PERFORMANCE REPORT".center(70),
        "=" * 70,
        f"Students analysed          : {len(dataframe)}",
        f"Class average percentage   : {dataframe['Percentage'].mean():.2f}%",
        f"Highest percentage         : {top_student['Percentage']:.2f}% "
        f"({top_student['Name']})",
        "",
        "Subject-wise averages:",
    ]
    for subject, average in averages.items():
        summary_lines.append(f"  {subject:<10}: {average:.2f}")
    summary_lines.extend(
        [
            "",
            "Grade distribution:",
        ]
    )
    for grade, count in grade_counts.items():
        summary_lines.append(f"  Grade {grade}: {count} student(s)")
    summary_lines.extend(
        [
            "",
            "Top 5 students by percentage:",
        ]
    )
    for rank, (_, row) in enumerate(
        dataframe.sort_values(["Percentage", "Name"], ascending=[False, True]).head(5).iterrows(),
        start=1,
    ):
        summary_lines.append(
            f"  {rank}. {row['Name']:<18} {row['Percentage']:>6.2f}%  Grade {row['Grade']}"
        )
    summary_lines.extend(
        [
            "",
            "Charts saved:",
            f"  {BAR_CHART}",
            f"  {PIE_CHART}",
            f"  {HISTOGRAM}",
            "=" * 70,
        ]
    )

    summary = "\n".join(summary_lines)
    with open(SUMMARY_FILE, "w", encoding="utf-8") as summary_file:
        summary_file.write(summary + "\n")
    print(summary)

if __name__ == "__main__":
    main()
