# ==========================================
# NEWS DETECTION MODULE
# ==========================================

from preprocessing import clean_text

SUSPICIOUS_KEYWORDS = [
    "shocking",
    "secret",
    "miracle",
    "guaranteed",
    "share immediately",
    "100% true",
    "unbelievable",
    "hidden truth",
    "forward this",
    "breaking"
]

def analyze_news(news):

    cleaned_news = clean_text(news)

    found_keywords = []

    for word in SUSPICIOUS_KEYWORDS:
        if word in cleaned_news:
            found_keywords.append(word)

    risk_score = min(len(found_keywords) * 20, 100)

    if risk_score >= 60:
        classification = "High Suspicion"
        reason = "Multiple suspicious expressions detected."

    elif risk_score >= 20:
        classification = "Needs Verification"
        reason = "Some suspicious expressions detected."

    else:
        classification = "No Listed Warning Signs"
        reason = "No listed suspicious expressions detected."

    return {
        "classification": classification,
        "risk_score": risk_score,
        "reason": reason,
        "keywords": found_keywords
    }# ==========================================
# NEWS DETECTION MODULE
# ==========================================

from preprocessing import clean_text

SUSPICIOUS_KEYWORDS = [
    "shocking",
    "secret",
    "miracle",
    "guaranteed",
    "share immediately",
    "100% true",
    "unbelievable",
    "hidden truth",
    "forward this",
    "breaking"
]

def analyze_news(news):

    cleaned_news = clean_text(news)

    found_keywords = []

    for word in SUSPICIOUS_KEYWORDS:
        if word in cleaned_news:
            found_keywords.append(word)

    risk_score = min(len(found_keywords) * 20, 100)

    if risk_score >= 60:
        classification = "High Suspicion"
        reason = "Multiple suspicious expressions detected."

    elif risk_score >= 20:
        classification = "Needs Verification"
        reason = "Some suspicious expressions detected."

    else:
        classification = "No Listed Warning Signs"
        reason = "No listed suspicious expressions detected."

    return {
        "classification": classification,
        "risk_score": risk_score,
        "reason": reason,
        "keywords": found_keywords
    }
