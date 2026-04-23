import pandas as pd
from app.analyzer import analyze_lead
from app.config import INPUT_FILE

def process_leads():
    df = pd.read_csv(INPUT_FILE)
    results = []

    for _, row in df.iterrows():
        analysis = analyze_lead(row.to_dict())

        results.append({
            "Name": row["Name"],
            "Email": row["Email"],
            "Company": row["Company Name"],
            "Score": analysis["lead_score"],
            "Industry": analysis["industry"],
            "Need": analysis["business_need"],
            "Action": analysis["recommended_action"]
        })

    return pd.DataFrame(results)
