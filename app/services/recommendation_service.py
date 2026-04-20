import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)


# ---------------------------------------
# Rule-Based Recommendations
# ---------------------------------------
def generate_rule_based(condition: str):

    rules = {

        "Flu": [
            "Get plenty of rest and sleep.",
            "Drink warm fluids and stay hydrated.",
            "Consult your doctor if fever lasts more than 3 days."
        ],

        "Common Cold": [
            "Drink warm water and soups regularly.",
            "Use steam inhalation for nasal congestion.",
            "Take adequate rest."
        ],

        "Allergy": [
            "Avoid allergens like dust or pollen.",
            "Keep surroundings clean and ventilated.",
            "Consult doctor if symptoms worsen."
        ]
    }

    return rules.get(
        condition,
        ["Maintain a healthy lifestyle and consult your doctor."]
    )


# ---------------------------------------
# LLM Recommendations
# ---------------------------------------
def generate_llm_recommendations(condition: str, symptoms: list):

    prompt = f"""
    Patient symptoms: {', '.join(symptoms)}
    Predicted condition: {condition}

    Generate 3 actionable lifestyle recommendations.

    Do NOT prescribe medicines.

    End with: Please consult your doctor.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# ---------------------------------------
# Hybrid Recommendation Engine
# ---------------------------------------
def generate_recommendations(condition: str, symptoms: list):

    try:

        advice = generate_llm_recommendations(condition, symptoms)

        return {
            "recommendation_type": "AI Generated",
            "advice": advice
        }

    except Exception as e:

        print("LLM ERROR:", e)

        return {
            "recommendation_type": "Rule-Based",
            "advice": generate_rule_based(condition)
        }