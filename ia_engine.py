import os
import sys  # For clear exit outputs
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Validate if API KEY exists before proceeding
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    print("❌ Error: GROQ_API_KEY not found in .env file")
    sys.exit(1)

client = Groq(api_key=groq_api_key)

def analyze_data_summary(statistical_summary):
    prompt = f"""
    Act as a Senior Business Consultant.
    Analyze the following sales statistical summary and identify:
    1. The 3 most important trends.
    2. Potential anomalies or risks.
    3. One actionable strategic recommendation.

    Data:
    {statistical_summary}
    
    Respond in a professional and concise format in SPANISH.
    """
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile", 
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ Error en el motor de IA (Groq): {str(e)}"