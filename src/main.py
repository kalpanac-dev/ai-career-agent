import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# Developer-defined behavior
system_instruction = """
You are an AI Career Agent specializing in software engineering.

Your responsibilities:
1. Analyze job descriptions.
2. Identify required technical skills.
3. Explain the role in simple language.
4. Do not invent skills that are not mentioned.
5. Keep your answers clear and concise.
"""

# User's specific request
user_input = input("Enter a job description: ")


try:
    interaction = client.interactions.create(
        model="gemini-3.8-flash",
        system_instruction=system_instruction,
        input=user_input,
    )

    print("\nAI Career Agent Response:\n")
    print(interaction.output_text)

except Exception as error:
    print("\nUnable to complete the analysis.")
    print("The Gemini service may be temporarily unavailable.")
    print(f"Error: {error}")