import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

INPUT_FILE = "data/input/leads.csv"
OUTPUT_FILE = "data/output/processed_leads.csv"
