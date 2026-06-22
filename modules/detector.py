def analyze_url(url):

    suspicious_words = [
        "login",
        "verify",
        "secure",
        "bank",
        "account",
        "update"
    ]

    score = 0
    found_words = []

    if not url.startswith("https://"):
        score += 2

    for word in suspicious_words:
        if word in url.lower():
            score += 1
            found_words.append(word)

    if len(url) > 50:
        score += 1

    if url.count(".") > 3:
        score += 1

    if score <= 1:
        risk = "Low"
    elif score <= 3:
        risk = "Medium"
    else:
        risk = "High"

    return {
        "https": "Yes" if url.startswith("https://") else "No",
        "keywords": ", ".join(found_words) if found_words else "None",
        "length": len(url),
        "risk": risk
    }