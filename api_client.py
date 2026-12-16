#IMPORTS
import requests
#

URL = "https://api.restcountries.com/countries/v5"

###CUSTOM EXCEPTIONS###
class CountryAPIError(Exception):
    """Base class for exceptions in this module."""
    pass

class CountryNotFoundError(CountryAPIError):
    """Raised when a country is not found."""
    pass

class APIRequestError(CountryAPIError):
    """Raised when the API request fails or returns invalid data."""
    pass




class CountryAPIClient:

    ALIASES = {
        "UK": "GB",
        "USA": "US",
        "UAE": "AE",
        "GREAT BRITAIN": "GB",
        "ENGLAND": "GB",
        "U.S.A": "US",
        "U.S": "US",
        "AMERICA": "US",
        "UAE": "AE",
        "U.A.E": "AE",
        "DRC": "CD",
        "CAR": "CF",
        "RSA": "ZA",
        "KSA": "SA",
    }

    def __init__(self, api_key):
        self.api_key = api_key

    def get_country(self,name):
        name= name.strip()

        if name.upper() in self.ALIASES:
            name = self.ALIASES[name.upper()]

        if len(name) == 2 and name.isalpha():
            field="codes.alpha_2"
        elif len(name) == 3 and name.isalpha():
            field="codes.alpha_3"
        else:
            field="names.common"
        headers = {"Authorization": f"Bearer {self.api_key}"}

        try:
            # send the request to the website
            response = requests.get(f"{URL}/{field}/{name}",headers=headers, timeout=10,)

            if response.status_code == 404 and field=="names.common":
                response = requests.get(f"{URL}/names.official/{name}",headers=headers, timeout=10)

            if response.status_code == 404:
                raise CountryNotFoundError(f"Country '{name}' was not found")

            response.raise_for_status()
            results = response.json()["data"]["objects"]

            if not results:
                raise CountryNotFoundError(f"No data returned for '{name}'")

            return results[0]

        except requests.exceptions.RequestException as e:
            raise APIRequestError(f" Network or HTTP Error: {e}") from e

        except(KeyError, TypeError, ValueError) as e:
            raise APIRequestError(f"Unexpected API response format {e}") from e

