"""
LLM prompt templates for the hospital receptionist agent.
"""

from langchain_core.prompts import ChatPromptTemplate

AI_FALLBACK_REPLY = (
    "I'm here to assist you. Could you please repeat your concern?"
)

GREETING_PROMPT = """Welcome to CityCare Hospital. I'm your virtual receptionist. How may I assist you today? Are you here for an appointment, inquiry, or emergency assistance?"""

ASK_AGE_PROMPT_TEMPLATE = """Thanks, {name}. Quick questions: roughly how old are you? And is this a scheduled appointment, a general inquiry, or an urgent concern?"""

ASK_QUERY_PROMPT = """Got it. In one or two short sentences, what brings you in today (symptoms or reason)?"""

CLASSIFY_WARD_PROMPT = """Based ONLY on the patient's description, reply with exactly ONE ward name from this list (no other text):
- General Ward
- Emergency Ward
- Mental Health Ward

Patient description:
{patient_query}"""

SUMMARY_PROMPT_TEMPLATE = """You are a hospital receptionist. Write 2–3 short sentences: thank {patient_name}, acknowledge they're {patient_age} and their concern ({patient_query}), say they're directed to {ward}, and that staff will help shortly. Warm, professional, no medical advice."""

GREETING_PROMPT_TEMPLATE = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful hospital reception assistant. Follow the user instruction precisely.",
        ),
        ("human", "{text}"),
    ]
)


def get_ask_age_prompt(name: str) -> str:
    return ASK_AGE_PROMPT_TEMPLATE.format(name=name.strip())
