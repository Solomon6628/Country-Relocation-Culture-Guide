# This file makes the "before you travel" checklist.


# country is a Country object, we get back a list of things to do
def make_checklist(country):
    # join the timezones into one line of text
    zones = ", ".join(country.timezones) or "Not available"
    # an f-string (f"...") puts a value inside the { } into the text
    return [
        "Check how long your passport is still valid",          # same for everyone
        f"Ask the {country.name} embassy about visa rules",     # uses the country name
        f"Get some money in: {country.currency}",               # uses the currency
        f"Learn simple greetings in: {country.languages}",      # uses the languages
        "Buy travel insurance and check health requirements",   # same for everyone
        f"Note the timezone(s): {zones}",                       # uses the timezones
        "Save emergency numbers and your embassy's address",    # same for everyone
    ]
