from google import genai
from google.genai import types


class RelocationGuide:
    def __init__ (self,api_key):
        self.api_key=api_key

    def create (self,country,purpose):

        models = ["gemini-4-hydrogen", "gemini-3.8-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite"]

        system_instructions = f"""You are an expert international travel planner.
        The goal is to create a simple relocation guide to a given country for the given purpose. 
        Also Use {country.details()} as facts . Cover culture, day to day life, money and finances as well
        Only give confirmed visa and permit rules;
        always refer user to the countries' embassy for up to date information.
        
        """
        prompt= f"Generate the travel guide to {country.name} for {purpose} purposes"


        try:
            client = genai.Client(api_key=self.api_key)

            for model in models:
                try:
                    response=client.models.generate_content(model=model,
                                                            config=types.GenerateContentConfig(
                                                            system_instruction=system_instructions)
                                                            ,contents=prompt)
                    return response.text
                except Exception:
                    pass

            raise ConnectionError("AI guide not available due to model availability/overload")

        except Exception:
            raise ConnectionError("AI Guide not available at the moment check Gemini API key") from None
