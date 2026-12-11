# This is the main file. It draws the screen and joins everyone's work.
import streamlit as st  # Streamlit turns Python into a web page

# bring in the code from our other files
import storage                                   # saving (Hassan Sani)
from api_client import CountryAPIClient          # getting data (Ahmed)
from checklist import make_checklist             # checklist (Solomon)
from comparator import CountryComparator         # comparing (Victor)
from country import Country                      # neat details (Victor)
from guide import RelocationGuide                # AI guide (Ahmed)
from timezone_tool import local_time, time_difference                   # time (Hassan Sani)
from validators import is_valid_code, is_valid_name, is_valid_timezone  # checks (Solomon)

st.title("Country Relocation & Culture Guide")  # big heading