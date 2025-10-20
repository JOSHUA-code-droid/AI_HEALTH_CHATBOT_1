# knowledge_base.py

# Rule-based knowledge base
rules = {
    "flu": {
        "symptoms": ["fever", "cough", "tiredness"],
        "advice": "Rest, stay hydrated, and take paracetamol for fever relief.",
        "medicine": "Paracetamol 500mg, Vitamin C"
    },
    "malaria": {
        "symptoms": ["fever", "chills", "headache"],
        "advice": "Visit a clinic for a blood test. Stay hydrated and rest.",
        "medicine": "ACT – only after doctor confirmation."
    },
    "migraine": {
        "symptoms": ["headache", "nausea", "sensitivity to light"],
        "advice": "Rest in a dark room and avoid noise. Stay hydrated.",
        "medicine": "Ibuprofen 400mg or Paracetamol 500mg (for mild pain)."
    },
    "covid": {
        "symptoms": ["fever", "dry cough", "loss of taste"],
        "advice": "Self-isolate, drink fluids, and monitor breathing. Seek medical attention if symptoms worsen.",
        "medicine": "Paracetamol for fever, Vitamin C & Zinc supplements"
    }
}

# Function to get diagnosis
def get_advice(user_input):
    user_input = user_input.lower()
    for disease, info in rules.items():
        if any(symptom in user_input for symptom in info["symptoms"]):
            return (f"Possible illness: {disease}\n"
                    f"💊 Advice: {info['advice']}\n"
                    f"💊 Suggested Medicine: {info['medicine']}\n"
                    f"⚠️ Disclaimer: Consult a doctor before taking any medication.")
    return "I could not match your symptoms. Please consult a doctor."
