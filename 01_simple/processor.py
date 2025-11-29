import csv
from stats import Stats

def stream_process_file(path: str):
    stats = Stats()

    with open(path, "r", encoding="utf-8", newline="") as csv_file:
        reader = csv.reader(csv_file)
        for row in reader:
            row_json = {
                "company": row[4],
                "country": row[6],
                "email": row[9],
                "website": row[11]
            }
            stats.add_entry(row_json)
    return stats
