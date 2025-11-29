from collections import Counter

class Stats:
    def __init__(self):
        self.total_lines = 0
        self.unique_countries = set()
        self.unique_companies = set()
        self.unique_websites = set()

        self.company_counter = Counter()
        self.website_counter = Counter()

    def add_entry(self, row):
        self.total_lines += 1

        country = row["country"]
        company = row["company"]
        website = row["website"]

        self.unique_countries.add(country)
        self.unique_companies.add(company)
        self.unique_websites.add(website)

        self.company_counter[company] += 1
        self.website_counter[website] += 1

    def report(self):
        return {
            "total_lines": self.total_lines,
            "countries_count": len(self.unique_countries),
            "companies_count": len(self.unique_companies),
            "websites_count": len(self.unique_websites),
            "top_10_companies": self.company_counter.most_common(10),
            "top_10_websites": self.website_counter.most_common(10),
        }
