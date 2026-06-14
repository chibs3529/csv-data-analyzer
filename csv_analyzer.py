import csv
import os
import math
from datetime import datetime
from collections import Counter


REPORT_FILE = "analysis_report.txt"


def load_csv(filepath):
    rows = []
    with open(filepath, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        for row in reader:
            rows.append(row)
    return headers, rows


def detect_column_types(headers, rows):
    """
    Tries to figure out whether each column is numeric or text.
    Just attempts to convert a sample of values and sees what sticks.
    """
    types = {}
    sample = rows[:50]  # check first 50 rows

    for col in headers:
        numeric_count = 0
        for row in sample:
            val = row[col].strip()
            if val == "":
                continue
            try:
                float(val.replace(",", ""))
                numeric_count += 1
            except ValueError:
                pass
        # if more than 80% of sampled values are numeric, treat as numeric
        types[col] = "numeric" if numeric_count / max(len(sample), 1) > 0.8 else "text"

    return types


def numeric_stats(values):
    nums = []
    for v in values:
        try:
            nums.append(float(v.strip().replace(",", "")))
        except (ValueError, AttributeError):
            pass

    if not nums:
        return None

    nums.sort()
    n = len(nums)
    total = sum(nums)
    mean = total / n

    # median
    mid = n // 2
    median = nums[mid] if n % 2 != 0 else (nums[mid - 1] + nums[mid]) / 2

    # standard deviation
    variance = sum((x - mean) ** 2 for x in nums) / n
    std_dev = math.sqrt(variance)

    return {
        "count":  n,
        "min":    round(min(nums), 4),
        "max":    round(max(nums), 4),
        "sum":    round(total, 4),
        "mean":   round(mean, 4),
        "median": round(median, 4),
        "std":    round(std_dev, 4),
    }


def text_stats(values):
    non_empty = [v.strip() for v in values if v.strip()]
    counts = Counter(non_empty)
    return {
        "count":    len(non_empty),
        "unique":   len(counts),
        "top":      counts.most_common(5),
        "empty":    len(values) - len(non_empty),
    }


def analyse(headers, rows, col_types):
    results = {}
    for col in headers:
        values = [row[col] for row in rows]
        if col_types[col] == "numeric":
            results[col] = {"type": "numeric", "stats": numeric_stats(values)}
        else:
            results[col] = {"type": "text", "stats": text_stats(values)}
    return results


def build_report(filepath, headers, rows, col_types, results):
    lines = [
        "CSV Data Analysis Report",
        "------------------------",
        f"File       : {os.path.basename(filepath)}",
        f"Generated  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Rows       : {len(rows)}",
        f"Columns    : {len(headers)}",
        "",
    ]

    numeric_cols = [c for c in headers if col_types[c] == "numeric"]
    text_cols    = [c for c in headers if col_types[c] == "text"]

    lines.append(f"Numeric columns  : {', '.join(numeric_cols) if numeric_cols else 'none'}")
    lines.append(f"Text columns     : {', '.join(text_cols) if text_cols else 'none'}")
    lines.append("")

    # numeric summaries
    if numeric_cols:
        lines.append("Numeric Column Statistics")
        lines.append("-" * 40)
        for col in numeric_cols:
            s = results[col]["stats"]
            if not s:
                lines.append(f"\n{col}: no valid numeric data")
                continue
            lines.append(f"\n{col}")
            lines.append(f"  count  : {s['count']}")
            lines.append(f"  min    : {s['min']}")
            lines.append(f"  max    : {s['max']}")
            lines.append(f"  mean   : {s['mean']}")
            lines.append(f"  median : {s['median']}")
            lines.append(f"  std    : {s['std']}")
            lines.append(f"  sum    : {s['sum']}")
        lines.append("")

    # text summaries
    if text_cols:
        lines.append("Text Column Summaries")
        lines.append("-" * 40)
        for col in text_cols:
            s = results[col]["stats"]
            lines.append(f"\n{col}")
            lines.append(f"  count   : {s['count']}")
            lines.append(f"  unique  : {s['unique']}")
            lines.append(f"  empty   : {s['empty']}")
            if s["top"]:
                lines.append("  top values:")
                for val, count in s["top"]:
                    lines.append(f"    {val:<30} {count}x")
        lines.append("")

    return "\n".join(lines)


def generate_sample_csv(filepath):
    headers = ["employee_id", "name", "department", "salary", "years_at_company", "performance_score"]
    data = [
        ["E001", "Alice Johnson",   "Engineering",  "85000", "4", "4.5"],
        ["E002", "Bob Mensah",      "Marketing",    "62000", "2", "3.8"],
        ["E003", "Carol Davies",    "Engineering",  "91000", "7", "4.9"],
        ["E004", "David Okafor",    "HR",           "54000", "1", "3.5"],
        ["E005", "Eva Martinez",    "Engineering",  "88000", "5", "4.7"],
        ["E006", "Frank Osei",      "Marketing",    "67000", "3", "4.1"],
        ["E007", "Grace Kim",       "Finance",      "74000", "6", "4.3"],
        ["E008", "Henry Adeyemi",   "HR",           "51000", "2", "3.2"],
        ["E009", "Irene Okonkwo",   "Finance",      "79000", "4", "4.6"],
        ["E010", "James Thornton",  "Engineering",  "95000", "9", "4.8"],
        ["E011", "Kate Williams",   "Marketing",    "61000", "1", "3.7"],
        ["E012", "Liam Nwosu",      "Finance",      "77000", "5", "4.2"],
        ["E013", "Mia Chen",        "Engineering",  "83000", "3", "4.4"],
        ["E014", "Noah Eze",        "HR",           "53000", "2", "3.6"],
        ["E015", "Olivia Scott",    "Marketing",    "65000", "4", "4.0"],
    ]

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data)

    print(f"Sample CSV created: '{filepath}'\n")


def main():
    print("CSV Data Analyzer")
    print("-----------------")

    filepath = input("\nCSV file path (press Enter for sample data): ").strip()

    if not filepath:
        filepath = "sample_data.csv"

    if not os.path.exists(filepath):
        if filepath == "sample_data.csv":
            generate_sample_csv(filepath)
        else:
            print(f"File not found: {filepath}")
            return

    print(f"\nLoading {filepath}...")
    headers, rows = load_csv(filepath)
    print(f"Loaded {len(rows)} rows, {len(headers)} columns\n")

    col_types = detect_column_types(headers, rows)
    results   = analyse(headers, rows, col_types)
    report    = build_report(filepath, headers, rows, col_types, results)

    print(report)

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"Report saved to {REPORT_FILE}")


if __name__ == "__main__":
    main()
