# csv-data-analyzer

A Python tool that takes any CSV file, automatically detects column types, computes statistics for numeric columns, and summarises categorical data. Results are printed to the terminal and saved as a report.

I built this because I kept needing quick summaries of CSV exports from various tools and didn't want to open Excel every time.

## How to run

No external libraries needed — uses Python's built-in csv and math modules.

```
python csv_analyzer.py
```

Press Enter when prompted to use the included sample data (an employee dataset), or provide a path to your own CSV file.

## What it does

For numeric columns it computes count, min, max, mean, median, standard deviation and sum.

For text columns it shows total count, number of unique values, empty cell count and the top 5 most frequent values.

Column types are detected automatically by sampling the first 50 rows — no configuration needed.

## Output

Results print to the terminal and are saved to `analysis_report.txt`.

## Works with any CSV

The tool handles most standard CSV formats including files exported from Excel, Google Sheets, or database tools. It strips commas from numbers and handles UTF-8 BOM encoding.

## Author

Onah Joshua — [GitHub](https://github.com/chibs3529)
