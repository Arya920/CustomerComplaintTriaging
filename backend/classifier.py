import re
from datetime import datetime, timedelta

# Simple rule-based classifier for the Hackathon MVP
# In a production setting, this would be replaced by an ML model (e.g., HuggingFace Transformers)

CATEGORIES = {
    "Billing": ["bill", "charge", "invoice", "payment", "money", "refund", "credit card", "overcharged"],
    "Technical Support": ["broken", "error", "bug", "crash", "login", "password", "loading", "slow", "down"],
    "Delivery": ["shipping", "tracking", "late", "missing", "package", "delivered", "box"],
    "General": [] # Default fallback
}

TEAMS = {
    "Billing": "Finance Team",
    "Technical Support": "IT Support",
    "Delivery": "Logistics Team",
    "General": "Customer Service"
}

PRIORITY_KEYWORDS = {
    "Critical": ["lawsuit", "sue", "cancel", "urgent", "immediate", "emergency", "scam", "fraud"],
    "High": ["angry", "upset", "unacceptable", "terrible", "worst", "broken", "missing", "late"],
    "Medium": ["delay", "issue", "problem", "help", "question", "confused", "stuck"],
    "Low": ["info", "feedback", "suggestion", "thanks", "hello"]
}

SLA_HOURS = {
    "Critical": 1,
    "High": 4,
    "Medium": 24,
    "Low": 48
}

def classify_and_route(text: str):
    text_lower = text.lower()
    
    # 1. Determine Category
    matched_category = "General"
    max_matches = 0
    for category, keywords in CATEGORIES.items():
        matches = sum(1 for kw in keywords if re.search(r'\b' + kw + r'\b', text_lower))
        if matches > max_matches:
            max_matches = matches
            matched_category = category
            
    # 2. Determine Priority
    assigned_priority = "Low"
    for priority in ["Critical", "High", "Medium", "Low"]:
        keywords = PRIORITY_KEYWORDS[priority]
        if any(re.search(r'\b' + kw + r'\b', text_lower) for kw in keywords):
            assigned_priority = priority
            break # Stop at highest priority matched
            
    # 3. Assign SLA
    hours = SLA_HOURS[assigned_priority]
    sla_deadline = (datetime.utcnow() + timedelta(hours=hours)).isoformat() + "Z"
    
    # 4. Route to Team
    team = TEAMS[matched_category]
    
    return {
        "category": matched_category,
        "priority": assigned_priority,
        "sla_deadline": sla_deadline,
        "team_routed_to": team,
        "status": "Open"
    }
