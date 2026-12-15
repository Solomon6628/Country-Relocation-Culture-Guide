# This is the main file. It draws the screen and joins everyone's work.
import streamlit as st  # Streamlit turns Python into a web page

# bring in the code from our other files
import storage                                   # saving (Hassan Sani)
from api_client import CountryAPIClient, CountryAPIError  # getting data (Ahmed)
from checklist import make_checklist             # checklist (Solomon)
from comparator import CountryComparator         # comparing (Victor)
from country import Country                      # neat details (Victor)
from guide import RelocationGuide                # AI guide (Ahmed)
from timezone_tool import local_time, time_difference                   # time (Hassan Sani)
from validators import is_valid_code, is_valid_name, is_valid_timezone  # checks (Solomon)

st.title("Country Relocation & Culture Guide")  # big heading

# read the two secret keys and set up our helpers
try:
    api = CountryAPIClient(st.secrets["COUNTRIES_KEY"])
    guide = RelocationGuide(st.secrets["GEMINI_KEY"])
except (KeyError, FileNotFoundError):  # a key or the secrets file is missing
    st.error("Add your two keys to .streamlit/secrets.toml")
    st.stop()  # stop here, nothing else can work without keys


@st.cache_data  # remembers results, so we use fewer API requests
def fetch(text):
    return api.get_country(text)


# check what the user typed, then get that country
def find_country(text):
    # reject it if it is not a name and not a code
    if not (is_valid_name(text) or is_valid_code(text)):
        raise ValueError("Enter a valid country name or code.")
    return Country(fetch(text.strip()))  # fetch the data and make it a Country


# the three tabs at the top of the page
search_tab, compare_tab, saved_tab = st.tabs(["Search", "Compare", "Saved"])

# ---------- TAB 1: SEARCH ----------
with search_tab:
    text = st.text_input("Country name or code", key="search")  # the search box
    if text:  # only continue after the user types something
        try:
            country = find_country(text)

            # show the name, flag and details
            st.subheader(country.name)
            if country.flag:
                st.image(country.flag, width=200)
            for label, value in country.details().items():
                st.write(f"**{label}:** {value}")  # ** makes the label bold
            # st.button is True only when it has just been clicked
            if st.button("Save to favourites"):
                storage.save("Favourites", country.name, country.details())
                st.success("Saved")

            # the checklist
            st.subheader("Before you travel")
            items = make_checklist(country)
            for item in items:
                st.checkbox(item, key=f"{country.name}-{item}")  # each box needs its own key
            if st.button("Save checklist"):
                storage.save("Checklists", country.name, items)
                st.success("Saved")

            # the AI guide
            st.subheader("AI guide")
            purpose = st.selectbox("Guide type", ["travel", "study", "relocation"])  # dropdown
            guide_key = f"guide-{country.name}-{purpose}"  # a label for this guide
            if st.button("Create guide"):
                with st.spinner("Writing..."):  # shows a loading circle
                    # session_state keeps the guide when the page reloads
                    st.session_state[guide_key] = guide.create(country, purpose)
            if guide_key in st.session_state:  # we already have a guide, so show it
                st.write(st.session_state[guide_key])
                if st.button("Save guide"):
                    storage.save("Guides", f"{country.name} ({purpose})", st.session_state[guide_key])
                    st.success("Saved")
        # show our friendly error message in a red box
        except (ValueError, ConnectionError, CountryAPIError) as error:
            st.error(str(error))

# ---------- TAB 2: COMPARE ----------
with compare_tab:
    first_text = st.text_input("First country", key="first")
    second_text = st.text_input("Second country", key="second")
    if first_text and second_text:  # wait until both boxes are filled
        try:
            first = find_country(first_text)
            second = find_country(second_text)
            rows = CountryComparator().compare(first, second)
            st.table(rows)  # show the side-by-side table
            if st.button("Save comparison"):
                storage.save("Comparisons", f"{first.name} vs {second.name}", rows)
                st.success("Saved")

            # keep only timezones that are written correctly
            first_zones = [z for z in first.timezones if is_valid_timezone(z)]
            second_zones = [z for z in second.timezones if is_valid_timezone(z)]
            if first_zones and second_zones:
                # some countries have many timezones, so let the user pick
                zone1 = st.selectbox(f"Timezone in {first.name}", first_zones)
                zone2 = st.selectbox(f"Timezone in {second.name}", second_zones)
                st.info(time_difference(zone1, zone2))
                st.write(f"Time now: {first.name} {local_time(zone1)}, {second.name} {local_time(zone2)}")
            else:
                st.info("Time difference not available.")
        except (ValueError, ConnectionError, CountryAPIError) as error:
            st.error(str(error))

# ---------- TAB 3: SAVED ----------
with saved_tab:
    st.button("Refresh")  # clicking any button reloads the page
    # go through each section, then each saved item in it
    for section, entries in storage.load_all().items():
        st.subheader(section)
        for name, content in entries.items():
            with st.expander(name):  # a box that opens when clicked
                st.write(content)