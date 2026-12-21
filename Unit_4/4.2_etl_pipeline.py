# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 4
# Question    : 4.2

import csv
import html
import json
import xml.etree.ElementTree as ET

SOURCE_CSV = "students.csv"
FILTERED_CSV = "students_filtered.csv"
JSON_FILE = "students_report.json"
XML_FILE = "students_report.xml"
HTML_FILE = "students_report.html"
SCORE_THRESHOLD = 75.0
FIELDNAMES = ["ID", "Name", "Branch", "Score", "Status"]

SAMPLE_ROWS = [
    {"ID": "S001", "Name": "Aarav Sharma", "Branch": "CSE", "Score": "88", "Status": "Pass"},
    {"ID": "S002", "Name": "Diya Patel", "Branch": "ECE", "Score": "76", "Status": "Pass"},
    {"ID": "S003", "Name": "Kabir Singh", "Branch": "ME", "Score": "64", "Status": "Pass"},
    {"ID": "S004", "Name": "Meera Nair", "Branch": "CSE", "Score": "92", "Status": "Pass"},
    {"ID": "S005", "Name": "Ishaan Verma", "Branch": "CE", "Score": "55", "Status": "Fail"},
    {"ID": "S006", "Name": "Ananya Rao", "Branch": "EEE", "Score": "81", "Status": "Pass"},
    {"ID": "S007", "Name": "Vivaan Joshi", "Branch": "CSE", "Score": "73", "Status": "Pass"},
    {"ID": "S008", "Name": "Sara Khan", "Branch": "ECE", "Score": "68", "Status": "Pass"},
    {"ID": "S009", "Name": "Aditya Menon", "Branch": "ME", "Score": "49", "Status": "Fail"},
    {"ID": "S010", "Name": "Priya Desai", "Branch": "CE", "Score": "85", "Status": "Pass"},
    {"ID": "S011", "Name": "Reyansh Gupta", "Branch": "EEE", "Score": "91", "Status": "Pass"},
    {"ID": "S012", "Name": "Nisha Iyer", "Branch": "CSE", "Score": "59", "Status": "Fail"},
    {"ID": "S013", "Name": "Arjun Bhat", "Branch": "ECE", "Score": "77", "Status": "Pass"},
    {"ID": "S014", "Name": "Tara Kulkarni", "Branch": "ME", "Score": "82", "Status": "Pass"},
    {"ID": "S015", "Name": "Krishna Pillai", "Branch": "CE", "Score": "63", "Status": "Pass"},
    {"ID": "S016", "Name": "Zoya Ahmed", "Branch": "EEE", "Score": "44", "Status": "Fail"},
]

def write_sample_csv():
    with open(SOURCE_CSV, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(SAMPLE_ROWS)

def read_records():
    records = []
    with open(SOURCE_CSV, "r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            score = float(row["Score"])
            if score < 0 or score > 100:
                raise ValueError("Score must be between 0 and 100.")
            records.append(
                {
                    "ID": row["ID"].strip(),
                    "Name": row["Name"].strip(),
                    "Branch": row["Branch"].strip(),
                    "Score": score,
                    "Status": row["Status"].strip(),
                }
            )
    return records

def summarize(values):
    total = 0.0
    minimum = values[0]
    maximum = values[0]
    for value in values:
        total += value
        if value < minimum:
            minimum = value
        if value > maximum:
            maximum = value
    return {
        "count": len(values),
        "mean": round(total / len(values), 2),
        "min": round(minimum, 2),
        "max": round(maximum, 2),
    }

def group_summary(records, key):
    grouped = {}
    for record in records:
        group = record[key]
        if group not in grouped:
            grouped[group] = []
        grouped[group].append(record["Score"])
    summary = {}
    for group in sorted(grouped):
        summary[group] = summarize(grouped[group])
    return summary

def write_filtered_csv(records):
    with open(FILTERED_CSV, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for record in records:
            writer.writerow(
                {
                    "ID": record["ID"],
                    "Name": record["Name"],
                    "Branch": record["Branch"],
                    "Score": f"{record['Score']:.2f}",
                    "Status": record["Status"],
                }
            )

def write_json(payload):
    with open(JSON_FILE, "w", encoding="utf-8") as json_file:
        json.dump(payload, json_file, indent=2, ensure_ascii=False)
        json_file.write("\n")

def write_xml(payload):
    root = ET.Element(
        "student-report",
        {
            "threshold": f"{payload['threshold']:.2f}",
            "source": payload["source"],
        },
    )

    overall = ET.SubElement(root, "overall-summary")
    for key, value in payload["overall_summary"].items():
        ET.SubElement(overall, key.replace("_", "-")).text = str(value)

    branches = ET.SubElement(root, "branch-summary")
    for branch, summary in payload["branch_summary"].items():
        branch_element = ET.SubElement(branches, "branch", {"name": branch})
        for key, value in summary.items():
            ET.SubElement(branch_element, key).text = str(value)

    records_element = ET.SubElement(
        root, "records", {"count": str(len(payload["records"]))}
    )
    for record in payload["records"]:
        ET.SubElement(
            records_element,
            "student",
            {
                "id": record["ID"],
                "name": record["Name"],
                "branch": record["Branch"],
                "score": f"{record['Score']:.2f}",
                "status": record["Status"],
            },
        )

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)

def write_html(payload):
    overall = payload["overall_summary"]
    branch_rows = "\n".join(
        "<tr>"
        f"<td>{html.escape(branch)}</td>"
        f"<td>{summary['count']}</td>"
        f"<td>{summary['mean']:.2f}</td>"
        f"<td>{summary['min']:.2f}</td>"
        f"<td>{summary['max']:.2f}</td>"
        "</tr>"
        for branch, summary in payload["branch_summary"].items()
    )
    record_rows = "\n".join(
        "<tr>"
        f"<td>{html.escape(record['ID'])}</td>"
        f"<td>{html.escape(record['Name'])}</td>"
        f"<td>{html.escape(record['Branch'])}</td>"
        f"<td>{record['Score']:.2f}</td>"
        f"<td><span class='badge {record['Status'].lower()}'>"
        f"{html.escape(record['Status'])}</span></td>"
        "</tr>"
        for record in payload["records"]
    )

    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Student ETL Report</title>
<style>
  :root {{ --ink: #172033; --muted: #5d6b82; --line: #dfe5ee; --accent: #2457c5; }}
  body {{ margin: 0; padding: 32px; font-family: "Segoe UI", Arial, sans-serif;
          color: var(--ink); background: #f4f7fb; }}
  .wrap {{ max-width: 960px; margin: 0 auto; background: #fff; padding: 30px 36px;
           border-radius: 12px; box-shadow: 0 10px 30px rgba(23, 32, 51, 0.08); }}
  h1 {{ margin-top: 0; color: var(--accent); }}
  h2 {{ margin-top: 28px; border-bottom: 2px solid var(--line); padding-bottom: 8px; }}
  .meta {{ color: var(--muted); font-size: 0.95rem; }}
  .cards {{ display: flex; gap: 14px; flex-wrap: wrap; margin: 18px 0; }}
  .card {{ flex: 1 1 140px; background: #eef4ff; border-radius: 8px; padding: 14px; }}
  .card strong {{ display: block; font-size: 1.35rem; color: var(--accent); }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 12px; }}
  th, td {{ padding: 9px 10px; border-bottom: 1px solid var(--line); text-align: left; }}
  th {{ background: #eef2f8; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 0.04em; }}
  tr:nth-child(even) td {{ background: #fafcff; }}
  .badge {{ padding: 3px 9px; border-radius: 999px; font-size: 0.82rem; font-weight: 600; }}
  .badge.pass {{ color: #12633b; background: #d9f5e5; }}
  .badge.fail {{ color: #9b1c1c; background: #fde2e2; }}
</style>
</head>
<body>
<div class="wrap">
  <h1>Student Performance ETL Report</h1>
  <p class="meta">Source: {html.escape(payload['source'])}
     | Score threshold: {payload['threshold']:.2f}</p>
  <div class="cards">
    <div class="card"><span>Total records</span><strong>{overall['count']}</strong></div>
    <div class="card"><span>Mean score</span><strong>{overall['mean']:.2f}</strong></div>
    <div class="card"><span>Minimum</span><strong>{overall['min']:.2f}</strong></div>
    <div class="card"><span>Maximum</span><strong>{overall['max']:.2f}</strong></div>
  </div>
  <h2>Branch Summary</h2>
  <table>
    <thead><tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr></thead>
    <tbody>{branch_rows}</tbody>
  </table>
  <h2>Records Meeting Threshold ({len(payload['records'])})</h2>
  <table>
    <thead><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr></thead>
    <tbody>{record_rows}</tbody>
  </table>
</div>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as html_file:
        html_file.write(document)

def main():
    write_sample_csv()
    records = read_records()
    filtered = []
    for record in records:
        if record["Score"] >= SCORE_THRESHOLD:
            filtered.append(record)
    overall = summarize([record["Score"] for record in records])
    branch_summary = group_summary(records, "Branch")

    payload = {
        "source": SOURCE_CSV,
        "threshold": SCORE_THRESHOLD,
        "overall_summary": overall,
        "branch_summary": branch_summary,
        "records": filtered,
    }

    write_filtered_csv(filtered)
    write_json(payload)
    write_xml(payload)
    write_html(payload)

    print("=" * 72)
    print("STRUCTURED DATA ETL PIPELINE".center(72))
    print("=" * 72)
    print(f"Source records          : {len(records)}")
    print(f"Threshold               : {SCORE_THRESHOLD:.2f}")
    print(f"Records meeting filter  : {len(filtered)}")
    print(f"Overall mean score      : {overall['mean']:.2f}")
    print(f"Overall min / max       : {overall['min']:.2f} / {overall['max']:.2f}")
    print("\nBranch summary:")
    for branch, summary in branch_summary.items():
        print(
            f"  {branch:<6} count={summary['count']:<3} "
            f"mean={summary['mean']:<7.2f} min={summary['min']:<7.2f} max={summary['max']:.2f}"
        )
    print("\nFiltered records:")
    for record in filtered:
        print(
            f"  {record['ID']:<6}{record['Name']:<18}{record['Branch']:<6}"
            f"{record['Score']:>6.2f}  {record['Status']}"
        )
    print("\nFiles created:")
    for filename in (FILTERED_CSV, JSON_FILE, XML_FILE, HTML_FILE):
        print(f"  {filename}")

if __name__ == "__main__":
    main()
