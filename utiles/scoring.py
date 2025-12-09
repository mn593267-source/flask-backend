RISK_WORDS = {
    "carding": 10,
    "credit card": 8,
    "credit": 5,
    "drugs": 12,
    "hacking": 10,
    "exploit": 8,
    "sell": 4,
    "buy": 4,
    "weapons": 15,
    "database": 10,
    "dump": 10,
    "ransomware": 18,
}

def calculate_risk(text):
    text = text.lower()
    score = 0
    found = {}

    for word, weight in RISK_WORDS.items():
        if word in text:
            c = text.count(word)
            score += c * weight
            found[word] = c

    if score > 100:
        score = 100

    return score, found
