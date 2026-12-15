git checkout main && cat << 'EOF' > README.md
# Country Relocation & Culture Guide

A Python and Streamlit web application built by **Group 4** to help users explore countries, compare relocation options, check local timezones, and prepare for international moves with an interactive relocation checklist and cultural guide.

---

## Features

* **Country Search & Profile:** Look up key facts about any country (capital, population, region, currency, languages, and timezone).
* **AI Cultural & Relocation Guide:** Generate practical relocation insights, cultural tips, and lifestyle guidance powered by Google Gemini.
* **Side-by-Side Country Comparison:** Compare two countries across key demographic, geographic, and practical relocation metrics.
* **Timezone & Travel Checklist:** Check local times and track essential pre-move tasks.
* **Saved Countries:** Bookmark countries of interest for quick access later.

---

## Team Members & Work Split

| Member | ID / Branch | Assigned Modules & Responsibilities |
| :--- | :--- | :--- |
| **Solomon Aniegboka** *(Group Leader)* | `NC-NY-000605` | `app.py`, `validators.py`, `checklist.py`, `README.md`, and project setup (`requirements.txt`, `.gitignore`, `.streamlit/secrets.toml.example`) — Main Streamlit UI, input validation, relocation checklist, and repository integration |
| **Ahmed** | `NC-NY-000599` | `api_client.py`, `guide.py` — External API integration (REST Countries & Gemini) and AI cultural guide generation |
| **Victor** | `NC-NY-000515` | `country.py`, `comparator.py` — Country data modeling and side-by-side country comparison logic |
| **Hassan Sani** | `NC-NY-000544` | `storage.py`, `timezone_tool.py` — Local data persistence for saved countries and timezone calculations |

---

## Project Structure

Country-Relocation-Culture-Guide/
├── .streamlit/
│   └── secrets.toml.example   # Template for required API keys
├── app.py                     # Main Streamlit application entry point
├── api_client.py              # REST Countries & Gemini API client
├── checklist.py               # Interactive relocation checklist
├── comparator.py              # Side-by-side country comparison logic
├── country.py                 # Country data model and formatting
├── guide.py                   # AI cultural and relocation guide generator
├── storage.py                 # Save/load bookmarked countries
├── timezone_tool.py           # Local time and timezone utilities
├── validators.py              # User input validation helpers
├── requirements.txt           # Python dependencies
├── .gitignore                 # Ignored local/secret files
└── README.md                  # Project documentation

---

## How to Clone and Run From GitHub

1. **Clone the repository and open the folder:**
   git clone https://github.com/Solomon6628/Country-Relocation-Culture-Guide.git
   cd Country-Relocation-Culture-Guide

2. **Install the required packages:**
   pip install -r requirements.txt

3. **Add your API keys:**
   Create a file named `.streamlit/secrets.toml` inside the project folder and paste your keys:
   COUNTRIES_KEY = "your-rest-countries-api-key"
   GEMINI_KEY = "your-google-gemini-api-key"

4. **Start the app:**
   streamlit run app.py
   Your browser will open automatically at http://localhost:8501.