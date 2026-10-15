import re

# Common patterns in Indian Smishing Scams
SCAM_PATTERNS = {
    "utility_cutoff": [
        r"electricity.*disconnect",
        r"power.*cut off",
        r"dear customer.*bill.*update",
        r"bsnl.*blocked today"
    ],
    "kyc_pan": [
        r"pan.*update",
        r"kyc.*expire",
        r"bank.*account.*suspend.*kyc",
        r"sbi.*block.*pan",
        r"hdfc.*reward.*kyc"
    ],
    "courier_customs": [
        r"parcel.*customs",
        r"fedex.*held",
        r"delivery.*fee",
        r"india post.*address missing"
    ],
    "lottery_reward": [
        r"won.*lottery",
        r"lucky draw",
        r"prize.*claim",
        r"credited.*account.*reward"
    ],
    "family_emergency": [
        r"accident.*send money",
        r"hospital.*urgent.*pay",
        r"arrested.*police.*bail"
    ]
}

MANIPULATION_TACTICS = {
    "urgency": [r"immediately", r"within \d+ hours", r"urgent", r"today", r"last warning"],
    "authority": [r"police", r"cbi", r"bank manager", r"customs", r"rbi"],
    "action": [r"click here", r"link", r"http", r"otp", r"download"]
}

def analyze_text_message(text: str):
    """
    Analyzes an SMS or WhatsApp message for smishing patterns.
    Returns verdict (Red, Amber, Green), matched category, and an explanation.
    """
    text_lower = text.lower()
    
    detected_category = None
    matched_patterns = []
    
    # 1. Check for specific scam categories
    for category, patterns in SCAM_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text_lower):
                detected_category = category
                matched_patterns.append(pattern)
                
    # 2. Check for manipulation tactics
    detected_tactics = []
    for tactic, patterns in MANIPULATION_TACTICS.items():
        if any(re.search(p, text_lower) for p in patterns):
            detected_tactics.append(tactic)
            
    # 3. Check for links
    has_link = "http" in text_lower or "www." in text_lower or ".com" in text_lower or ".in" in text_lower
    if has_link and "action" not in detected_tactics:
        detected_tactics.append("action")

    # 4. Fusion and Decision Logic
    verdict = "Green"
    reason = "Looks safe, but always verify the sender."
    threat_score = 0.0

    if detected_category:
        verdict = "Red"
        threat_score = 0.9
        
        if detected_category == "utility_cutoff":
            reason = "Power companies do not threaten cutoff tonight by message. This is fake."
        elif detected_category == "kyc_pan":
            reason = "Real banks never ask you to update KYC through a link."
        elif detected_category == "courier_customs":
            reason = "You did not order this parcel. Do not press anything."
        elif detected_category == "lottery_reward":
            reason = "You cannot win a lottery you did not enter. Do not click."
        elif detected_category == "family_emergency":
            reason = "Call your family member on their saved number immediately."
            
    elif "urgency" in detected_tactics and "action" in detected_tactics:
        verdict = "Red"
        threat_score = 0.8
        reason = "Message demands urgent action via a link. Highly suspicious."
        
    elif has_link or "action" in detected_tactics:
        verdict = "Amber"
        threat_score = 0.5
        reason = "Contains a link or asks for action. Do not click if unknown."
        
    elif len(detected_tactics) > 0:
        verdict = "Amber"
        threat_score = 0.4
        reason = "Contains suspicious urgency or authority claims. Be careful."

    return {
        "verdict": verdict,
        "reason": reason,
        "threat_score": threat_score,
        "category": detected_category,
        "tactics": detected_tactics,
        "has_link": has_link
    }
