# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 4 - File Handling & Introduction to NumPy
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

SAMPLE_LOGS = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:02:11 INFO User login completed",
    "2026-12-01 09:04:25 WARNING High memory usage detected",
    "2026-12-01 09:06:18 INFO Database connection established",
    "2026-12-01 09:08:42 ERROR Database query failed",
    "2026-12-01 09:10:03 INFO Retry started for database query",
    "2026-12-01 09:11:15 INFO Database query completed",
    "2026-12-01 09:14:20 WARNING Slow response from payment service",
    "2026-12-01 09:16:45 INFO Payment service response received",
    "2026-12-01 09:18:07 INFO User profile updated",
    "2026-12-01 09:21:33 ERROR File upload failed due to permission error",
    "2026-12-01 09:23:10 INFO File upload retry started",
    "2026-12-01 09:24:58 INFO File upload completed",
    "2026-12-01 09:27:12 WARNING CPU usage above normal level",
    "2026-12-01 09:30:30 INFO Scheduled backup started",
    "2026-12-01 09:34:41 INFO Scheduled backup completed",
    "2026-12-01 09:37:19 ERROR Network timeout during health check",
    "2026-12-01 09:39:01 INFO Health check retry completed",
    "2026-12-01 09:42:22 WARNING Disk space is running low",
    "2026-12-01 09:45:00 INFO Server monitoring active",
    "2026-12-01 09:48:13 INFO New user registration completed",
    "2026-12-01 09:50:46 ERROR Authentication service unavailable",
    "2026-12-01 09:52:05 INFO Authentication service restored",
    "2026-12-01 09:55:29 INFO Server status healthy",
]


def create_sample_log():
    if not LOG_FILE.exists():
        with LOG_FILE.open("w", encoding="utf-8") as file:
            file.write("\n".join(SAMPLE_LOGS) + "\n")


def analyze_log():
    create_sample_log()
    with LOG_FILE.open("r", encoding="utf-8") as file:
        lines = file.readlines()

    severity_counts = Counter()
    word_counts = Counter()
    total_words = 0
    total_characters = 0
    for line in lines:
        total_characters += len(line)
        severity_match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
        if severity_match:
            severity_counts[severity_match.group(1)] += 1
        words = re.findall(r"[A-Za-z]+", line.lower())
        word_counts.update(words)
        total_words += len(words)

    # Ignore common log words so the top-five list is more meaningful.
    ignored = {"info", "warning", "error", "the", "is", "to", "from", "for", "and", "in", "of"}
    top_words = [(word, count) for word, count in word_counts.most_common() if word not in ignored][:5]

    report_lines = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 35,
        f"Source file: {LOG_FILE.name}",
        f"Total lines: {len(lines)}",
        f"Total words: {total_words}",
        f"Total characters: {total_characters}",
        "",
        "Severity counts:",
        f"INFO: {severity_counts.get('INFO', 0)}",
        f"WARNING: {severity_counts.get('WARNING', 0)}",
        f"ERROR: {severity_counts.get('ERROR', 0)}",
        "",
        "Top 5 frequent words:",
    ]
    report_lines.extend(f"{rank}. {word}: {count}" for rank, (word, count) in enumerate(top_words, start=1))
    report_text = "\n".join(report_lines) + "\n"
    with REPORT_FILE.open("w", encoding="utf-8") as report:
        report.write(report_text)
    with AUDIT_FILE.open("a", encoding="utf-8") as audit:
        audit.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

    print(report_text)
    print(f"Report written to {REPORT_FILE.name}")
    print(f"Execution timestamp appended to {AUDIT_FILE.name}")


if __name__ == "__main__":
    analyze_log()
