import pandas as pd
from app.config import OUTPUT_FILE

def save_to_csv(df):
    df.to_csv(OUTPUT_FILE, index=False)
