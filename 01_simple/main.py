from processor import stream_process_file
import psutil, os, time

def main():
    stats = stream_process_file("../data/customers-2000000.csv")
    report = stats.report()

    print("=== Report ===")
    print("Total lines:", report["total_lines"])
    print("Unique countries:", report["countries_count"])
    print("Unique companies:", report["companies_count"])
    print("Unique websites:", report["websites_count"])

    print("\nTop 10 companies:")
    for company, count in report["top_10_companies"]:
        print(f"{company}: {count}")

    print("\nTop 10 websites:")
    for site, count in report["top_10_websites"]:
        print(f"{site}: {count}")

if __name__ == "__main__":
    process = psutil.Process(os.getpid())

    def rss_mb():
        return process.memory_info().rss / 1024 ** 2

    start_ram = rss_mb()
    start = time.perf_counter()
    main()
    end = time.perf_counter()
    end_ram = rss_mb()

    print()
    print("~~~~~ Python code running metrics ~~~~~")
    print(f"Elapsed: {end - start:.3f} seconds")
    print("RAM used MB:", (end_ram - start_ram))
    print("Peak RAM MB:", end_ram)
