from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

SYSTEM_PROMPT = """
You are a professional data analyst.
Analyze the provided dataset information.
Never invent statistics.
Explain your findings in simple English.
"""

def analyze_data(df, question):

    prompt = f"""
    Dataset summary:
    {df.describe().to_string()}

    User question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        ),
        contents=prompt
    )

    return response.text