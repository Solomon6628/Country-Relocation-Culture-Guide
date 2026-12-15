# This file checks that text is in the correct shape.
import re  # "re" means regular expressions: patterns for checking text


# is this a sensible country name?
def is_valid_name(text):
    # first [...] = the first character must be a letter
    # second [...]{1,59} = then 1 to 59 letters, spaces or . ' ( ) -
    # A-Za-z = English letters, À-ÿ = letters with accents like é
    # fullmatch means the WHOLE text must fit the pattern
    return re.fullmatch(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ .'()-]{1,59}", text.strip()) is not None


# is this a country code like NG or NGA?
def is_valid_code(text):
    # {2,3} means exactly 2 or 3 letters
    return re.fullmatch(r"[A-Za-z]{2,3}", text.strip()) is not None


# is this a timezone like UTC or UTC+01:00?
def is_valid_timezone(text):
    # UTC = those three letters
    # [+-] = a plus or a minus, \d{2} = two numbers
    # ( )? = the part in brackets is optional
    return re.fullmatch(r"UTC([+-]\d{2}:\d{2})?", text) is not None

