import json
from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def analyze_lead(lead):
    prompt = f'''
Return ONLY JSON:
{{
  "lead_score": number,
  "industry": "",
  "business_need": "",
  "recommended_action": ""
}}

Lead Info:
Name: {lead['Name']}
Company: {lead['Company Name']}
Job Title: {lead['Job Title']}
Message: {lead['Message from Lead']}
'''

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    try:
        return json.loads(response.choices[0].message.content)
    except:
        return {
            "lead_score": 50,
            "industry": "Unknown",
            "business_need": "Unknown",
            "recommended_action": "Manual review"
        }
