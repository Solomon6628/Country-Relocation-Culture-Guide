# This file turns raw country data into a neat Country object.


class Country:
    # One Country object holds the details of one country.
    def __init__(self, data):
        # Use .get() so missing information does not crash the program.
        self.name = data.get("names", {}).get("common") or "Not available"
        self.capital = self.join_names(data.get("capitals"))
        self.currency = self.join_names(data.get("currencies"))
        self.languages = self.join_names(data.get("languages"))

        self.population = data.get("population")
        self.region = data.get("region") or "Not available"

        # The flag may be missing from the API response.
        self.flag = (data.get("flag") or {}).get("url_png")
        self.timezones = data.get("timezones") or []

    # Convert a list of dictionaries into a comma-separated string.
    def join_names(self, items):
        names = [
            item["name"]
            for item in (items or [])
            if isinstance(item, dict) and item.get("name")
        ]

        return ", ".join(names) or "Not available"

    # Return the country's information in a format ready for display.
    def details(self):
        if isinstance(self.population, (int, float)) and self.population > 0:
            population = f"{self.population:,}"
        else:
            population = "Not available"

        return {
            "Capital": self.capital,
            "Currency": self.currency,
            "Languages": self.languages,
            "Population": population,
            "Region": self.region,
            "Timezones": ", ".join(self.timezones) or "Not available",
        }


# This test runs only when country.py is run directly.
if __name__ == "__main__":
    sample = {
        "names": {"common": "Canada"},
        "capitals": [{"name": "Ottawa"}],
        "currencies": [{"name": "Canadian dollar"}],
        "languages": [{"name": "English"}, {"name": "French"}],
        "population": 41798407,
        "region": "Americas",
        "flag": {"url_png": "https://example.com/canada.png"},
        "timezones": ["UTC-05:00"],
    }

    country = Country(sample)

    print(country.name, country.details())
    print(Country({}).details())
