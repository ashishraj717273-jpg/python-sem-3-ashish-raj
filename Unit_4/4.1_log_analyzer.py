# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 4
# Question    : 4.1

from datetime import datetime

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

SAMPLE_LOG_LINES = [
    "2026-12-01 09:00:01 INFO Server started successfully",
    "2026-12-01 09:01:12 INFO User login successful for user alice",
    "2026-12-01 09:02:44 WARNING High memory usage detected",
    "2026-12-01 09:03:10 INFO Database connection established",
    "2026-12-01 09:04:55 ERROR Payment gateway timeout for order 1042",
    "2026-12-01 09:05:30 INFO Request processed in 120 ms",
    "2026-12-01 09:06:12 WARNING Slow database query detected",
    "2026-12-01 09:07:08 INFO Cache warmed for product catalog",
    "2026-12-01 09:08:45 ERROR Database deadlock in payment worker",
    "2026-12-01 09:09:20 INFO User logout completed for user alice",
    "2026-12-01 09:10:03 INFO Request routed to payment service",
    "2026-12-01 09:11:38 WARNING Cache miss rate above threshold",
    "2026-12-01 09:12:51 INFO Order 1042 created successfully",
    "2026-12-01 09:13:22 ERROR Payment authorization failed for order 1042",
    "2026-12-01 09:14:07 INFO Retry request queued for payment service",
    "2026-12-01 09:15:19 WARNING Request latency exceeded 500 ms",
    "2026-12-01 09:16:41 INFO Database backup completed",
    "2026-12-01 09:17:02 INFO User login successful for user bob",
    "2026-12-01 09:18:33 ERROR Cache server connection refused",
    "2026-12-01 09:19:14 INFO Request served from cache",
    "2026-12-01 09:20:55 WARNING Disk usage reached 80 percent",
    "2026-12-01 09:21:26 INFO Payment service health check passed",
    "2026-12-01 09:22:47 INFO Database index rebuilt",
    "2026-12-01 09:23:18 WARNING Payment retry scheduled",
    "2026-12-01 09:24:09 ERROR Request timeout in checkout service",
    "2026-12-01 09:25:32 INFO User session refreshed",
    "2026-12-01 09:26:11 INFO Request completed successfully",
    "2026-12-01 09:27:49 WARNING Database connection pool almost full",
    "2026-12-01 09:28:05 INFO Cache cleanup completed",
    "2026-12-01 09:29:44 ERROR Payment service unavailable",
]

STOP_WORDS = {
    "the", "and", "for", "from", "with", "this", "that", "was", "were",
    "has", "have", "had", "into", "above", "below", "after", "before",
    "successfully", "completed", "detected", "order", "ms", "percent",
    "info", "warning", "error",
}

def write_sample_log():
    with open(LOG_FILE, "w", encoding="utf-8") as log_file:
        for line in SAMPLE_LOG_LINES:
            log_file.write(line + "\n")

def analyse_log():
    with open(LOG_FILE, "r", encoding="utf-8") as log_file:
        lines = log_file.readlines()

    severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for line in lines:
        for severity in ("INFO", "WARNING", "ERROR"):
            if f" {severity} " in line:
                severity_counts[severity] += 1
                break

    text = "".join(lines)
    word_counts = {}
    for raw_word in text.lower().split():
        word = raw_word.strip(".,;:!?\"'()[]{}<>")
        if len(word) <= 2 or word in STOP_WORDS:
            continue
        alpha_check = word.replace("-", "").replace("_", "")
        if not alpha_check.isalpha():
            continue
        word_counts[word] = word_counts.get(word, 0) + 1

    return lines, severity_counts, word_counts

def top_five_words(word_counts):
    ranked = []
    for word, count in word_counts.items():
        ranked.append([count, word])
    ranked.sort(reverse=True)
    return ranked[:5]

def build_report(lines, severity_counts, word_counts):
    text = "".join(lines)
    total_words = len(text.split())
    total_characters = len(text)
    top_words = top_five_words(word_counts)

    report_lines = [
        "=" * 68,
        "SERVER LOG ANALYSIS REPORT".center(68),
        "=" * 68,
        f"Generated at      : {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"Source file       : {LOG_FILE}",
        f"Total lines       : {len(lines)}",
        f"Total words       : {total_words}",
        f"Total characters  : {total_characters}",
        "-" * 68,
        "SEVERITY BREAKDOWN",
        "-" * 68,
    ]

    for severity in ("INFO", "WARNING", "ERROR"):
        report_lines.append(f"  {severity:<10}: {severity_counts[severity]}")

    report_lines.extend(
        [
            "-" * 68,
            "TOP 5 MOST FREQUENT WORDS",
            "-" * 68,
        ]
    )
    for rank, entry in enumerate(top_words, start=1):
        count = entry[0]
        word = entry[1]
        report_lines.append(f"  {rank}. {word:<20} {count} occurrence(s)")

    report_lines.extend(
        [
            "=" * 68,
            "Analysis complete. See audit.txt for the execution trail.",
        ]
    )
    return "\n".join(report_lines)

def main():
    write_sample_log()
    lines, severity_counts, word_counts = analyse_log()
    report = build_report(lines, severity_counts, word_counts)

    with open(REPORT_FILE, "w", encoding="utf-8") as report_file:
        report_file.write(report + "\n")

    with open(AUDIT_FILE, "a", encoding="utf-8") as audit_file:
        audit_file.write(
            f"{datetime.now():%Y-%m-%d %H:%M:%S} | report generated | "
            f"lines={len(lines)} | INFO={severity_counts['INFO']} "
            f"WARNING={severity_counts['WARNING']} ERROR={severity_counts['ERROR']}\n"
        )

    print(report)
    print(f"\nReport written to : {REPORT_FILE}")
    print(f"Audit appended to : {AUDIT_FILE}")

if __name__ == "__main__":
    main()
