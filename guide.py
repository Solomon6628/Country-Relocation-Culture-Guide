from google import genai
from google.genai import types


class RelocationGuide:
    def __init__ (self,api_key):
        self.api_key=api_key

    def create (self,country,purpose):

        SYSTEM_INSTRUCTIONS = f"""You are an expert international travel planner.
        The goal is to create a simple relocation guide to a given country for the given purpose. 
        Also Use {country.details()} as facts . Cover culture, day to day life, money and finances as well
        Only give confirmed visa and permit rules
        always refer user to the countries' embassy for up to date information.
        
        """
        prompt= f"Generate the travel guide to {country.name} for {purpose} purposes"

        try:
            client=genai.Client(api_key= self.api_key)
            response=client.models.generate_content(model="gemini-3.5-flash-lite",
                                                    config=types.GenerateContentConfig(
                                                    system_instruction=SYSTEM_INSTRUCTIONS)
                                                    , contents=prompt)
            return response.text
        except Exception:
            raise ConnectionError("AI Guide not available check Gemini API key")

####For Self Testing

# if __name__ == "__main__":
#     #try:
#         class FakeCountry:
#             name = "Canada"
#
#             def details(self):
#                 return {"Capital": "Ottawa"}
#         key = input()  #"Paste your Gemini key: " type the key, never save it in the code
#         print(RelocationGuide(key).create(FakeCountry(), "Relocation"))
#     #except Exception as e:
#            # print(f"{e}")
#

