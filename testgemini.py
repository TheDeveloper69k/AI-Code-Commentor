import sys
import google.generativeai as genai
import os
from dotenv import load_dotenv

if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

try:
    model = genai.GenerativeModel("gemini-flash-latest")
    response = model.generate_content("Hello Gemini, how are you?")
    print("✅ API Test Successful!")
    print(response.text)
except Exception as e:
    print(f"❌ API Error: {e}")
