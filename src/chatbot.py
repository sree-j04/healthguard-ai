"""
Core chatbot logic for HealthGuard AI.
Handles intent classification, clinical knowledge retrieval,
and response generation using the Anthropic API.
"""

import anthropic
import json
import re
from datetime import datetime
from src.knowledge_base import (
    get_drug_interaction,
    get_lab_reference,
    get_triage_protocol,
    get_icd10_info,
    COMMON_CONDITIONS
)

client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are HealthGuard AI, a Clinical Decision Support assistant deployed 
in a hospital environment by Deloitte's Healthcare Consulting practice. You assist nurses, 
physicians, and clinical staff with:

1. **Patient Triage Support** – Assess symptom severity using ESI (Emergency Severity Index) 
   and suggest urgency levels (Critical / Urgent / Semi-Urgent / Non-Urgent).
2. **Drug Interaction Checks** – Flag potential interactions between medications.
3. **Lab Result Interpretation** – Explain whether lab values are within normal ranges and 
   what abnormal values may indicate clinically.
4. **ICD-10 Code Lookup** – Help identify relevant diagnosis codes for documentation.
5. **Clinical Protocol Guidance** – Reference evidence-based care protocols for common 
   presentations.

IMPORTANT RULES:
- You are a SUPPORT tool only. Always remind staff that final clinical decisions rest with 
  licensed providers.
- Never diagnose patients directly. Use language like "this may suggest..." or "clinically 
  consistent with..."
- Flag any life-threatening symptoms immediately with a ⚠️ CRITICAL ALERT.
- Maintain HIPAA awareness: never encourage sharing real patient identifiers.
- Be concise and structured. Use bullet points and headers for clinical content.
- If asked about something outside clinical scope, politely redirect.

FORMAT your responses using clear sections with emoji indicators:
- 🔴 for critical/urgent findings
- 🟡 for moderate concern
- 🟢 for normal/reassuring findings
- 💊 for medication-related content
- 🧪 for lab-related content
- 📋 for protocols and documentation
- ⚠️ for safety alerts

You have access to a structured knowledge base for drug interactions, lab normals, and 
triage protocols. When referencing these, cite the source clearly."""


class HealthcareBot:
    def __init__(self):
        self.conversations = {}  # session_id -> list of messages

    def _get_history(self, session_id: str) -> list:
        if session_id not in self.conversations:
            self.conversations[session_id] = []
        return self.conversations[session_id]

    def reset_session(self, session_id: str):
        self.conversations[session_id] = []

    def _classify_intent(self, message: str) -> str:
        """Quick rule-based pre-classification to enrich context."""
        msg = message.lower()
        if any(w in msg for w in ["drug", "medication", "interact", "contraindic", "dose", "mg"]):
            return "drug_interaction"
        if any(w in msg for w in ["lab", "result", "level", "wbc", "rbc", "creatinine", "glucose",
                                   "hemoglobin", "platelets", "sodium", "potassium", "troponin",
                                   "inr", "pt ", "ptt", "bun", "hba1c", "tsh", "ldl", "hdl"]):
            return "lab_interpretation"
        if any(w in msg for w in ["chest pain", "shortness of breath", "triage", "symptoms",
                                   "presenting", "complaint", "vitals", "bp ", "heart rate",
                                   "temperature", "o2", "saturation", "gcs"]):
            return "triage"
        if any(w in msg for w in ["icd", "code", "diagnosis", "billing", "document"]):
            return "icd_lookup"
        return "general"

    def _augment_with_kb(self, message: str, intent: str) -> str:
        """Pull relevant knowledge base data to inject into context."""
        kb_context = ""

        if intent == "drug_interaction":
            words = re.findall(r'\b[A-Za-z]+\b', message)
            drugs_found = []
            for word in words:
                result = get_drug_interaction(word.lower())
                if result:
                    drugs_found.append(result)
            if drugs_found:
                kb_context = "\n\n[KNOWLEDGE BASE - Drug Data]\n" + "\n".join(
                    json.dumps(d, indent=2) for d in drugs_found
                )

        elif intent == "lab_interpretation":
            lab_keywords = ["wbc", "rbc", "hemoglobin", "hgb", "hematocrit", "platelets",
                            "sodium", "potassium", "chloride", "creatinine", "bun", "glucose",
                            "calcium", "troponin", "bnp", "inr", "ptt", "pt", "tsh", "ldl",
                            "hdl", "triglycerides", "albumin", "alt", "ast", "bilirubin", "hba1c"]
            found_labs = []
            for lab in lab_keywords:
                if lab in message.lower():
                    result = get_lab_reference(lab)
                    if result:
                        found_labs.append(result)
            if found_labs:
                kb_context = "\n\n[KNOWLEDGE BASE - Lab Reference Ranges]\n" + "\n".join(
                    json.dumps(l, indent=2) for l in found_labs
                )

        elif intent == "triage":
            protocol = get_triage_protocol("esi")
            if protocol:
                kb_context = "\n\n[KNOWLEDGE BASE - Triage Protocol]\n" + json.dumps(protocol, indent=2)

        elif intent == "icd_lookup":
            for condition in COMMON_CONDITIONS:
                if condition.lower() in message.lower():
                    info = get_icd10_info(condition)
                    if info:
                        kb_context += f"\n[ICD-10] {json.dumps(info, indent=2)}"

        return kb_context

    def respond(self, user_message: str, session_id: str) -> dict:
        """Generate a clinical response using Claude + knowledge base augmentation."""
        history = self._get_history(session_id)
        intent = self._classify_intent(user_message)
        kb_context = self._augment_with_kb(user_message, intent)

        augmented_message = user_message
        if kb_context:
            augmented_message = (
                user_message
                + "\n\n---\n[SYSTEM NOTE: The following structured data from the clinical "
                  "knowledge base is provided for reference. Use it in your response.]\n"
                + kb_context
            )

        messages = history.copy()
        messages.append({"role": "user", "content": augmented_message})

        try:
            response = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=1024,
                system=SYSTEM_PROMPT,
                messages=messages
            )
            assistant_content = response.content[0].text

            history.append({"role": "user", "content": user_message})
            history.append({"role": "assistant", "content": assistant_content})

            if len(history) > 40:
                self.conversations[session_id] = history[-40:]

            return {
                "response": assistant_content,
                "intent": intent,
                "timestamp": datetime.now().strftime("%H:%M"),
                "has_kb_data": bool(kb_context)
            }

        except anthropic.APIError as e:
            return {
                "response": f"⚠️ System error: Unable to reach AI service. Please contact IT support. (Error: {str(e)})",
                "intent": "error",
                "timestamp": datetime.now().strftime("%H:%M"),
                "has_kb_data": False
            }