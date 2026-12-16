# This file compares two countries side by side.


class CountryComparator:
    # first and second are two Country objects.
    def compare(self, first, second):
        # A country should not be compared with itself.
        if first.name == second.name:
            raise ValueError("Choose two different countries.")

        first_details = first.details()
        second_details = second.details()

        rows = []

        # Make one table row for every country detail.
        for item in first_details:
            rows.append({
                "Detail": item,
                first.name: first_details[item],
                second.name: second_details.get(item, "Not available"),
            })

        return rows


# This test runs only when comparator.py is run directly.
if __name__ == "__main__":
    # FakeCountry lets us test without needing the API or country.py.
    class FakeCountry:
        def __init__(self, name, capital):
            self.name = name
            self.capital = capital

        def details(self):
            return {"Capital": self.capital}

    nigeria = FakeCountry("Nigeria", "Abuja")
    ghana = FakeCountry("Ghana", "Accra")

    print(CountryComparator().compare(nigeria, ghana))
