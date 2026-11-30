import re

def load_spam_words(file_path='/clicfloapps/SpamDetect/spam_api/checker/spamwords.txt'):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        return [line.strip().lower() for line in f if line.strip()]

def find_spam_words(content, spam_words):
    found = []
    for word in spam_words:
        # Using regex word boundaries to catch exact phrases
        if re.search(rf"\b{re.escape(word)}\b", content, re.IGNORECASE):
            found.append(word)
    return found

def rewrite_content(content, found_words):
    safe_replacements = {
    "free": "complimentary",
    "buy now": "explore now",
    "click here": "visit our page",
    "urgent": "important",
    "winner": "successful participant",
    "guaranteed": "reliable",
    "limited time": "short-term",
    "act now": "take action",
    "earn money": "generate income",
    "investment": "financial plan",
    "unsubscribe": "opt out",
    "make money fast": "build income gradually",
    "work from home": "remote opportunity",
    "no cost": "at no charge",
    "apply now": "submit your interest",
    "order now": "place your request",
    "instant access": "immediate entry",
    "exclusive deal": "special offer",
    "lowest price": "most competitive rate",
    "risk-free": "with confidence",
    "amazing offer": "great opportunity",
    "100% free": "zero-cost",
    "limited seats": "spots are filling fast",
    "special promotion": "limited-time offer",
    "claim your prize": "redeem your reward",
    "double your income": "increase your revenue",
    "fast cash": "quick payout",
    "get paid": "receive compensation",
    "win big": "achieve great rewards",
    "hot deal": "popular offer",
    "extra income": "additional earnings",
    "miracle": "exceptional result",
    "unsecured credit": "credit opportunity",
    "no fees": "zero charges",
    "congratulations": "well done",
    "cash bonus": "extra reward",
    "urgent response needed": "prompt reply appreciated",
    "easy money": "simple earning method",
    "increase sales": "boost revenue",
    "income opportunity": "earning potential",
    "you're selected": "you’ve been invited",
    "this isn't spam": "this is a genuine message",
    "buy direct": "purchase from source",
    "act immediately": "respond promptly",
    "don't miss out": "stay informed",
    "access now": "view details",
    "secret deal": "exclusive opportunity",
    "click below": "follow the link",
    "trial offer": "introductory access",
    "get rich": "build wealth",
    "once in a lifetime": "rare chance",
    "lowest rate": "best value",
    "exclusive invitation": "private invite",
    "big savings": "significant discount",
    "claim now": "redeem now",
    "join free": "enroll at no cost",
    "guaranteed results": "expected outcomes",
    "money-back guarantee": "satisfaction assured",
    "no hidden fees": "transparent pricing",
    "stop further emails": "manage your preferences",
    "cancel at any time": "no long-term commitment",
    "you’ve won": "you’ve earned a reward",
    "explore now": "learn more",
    "visit our page": "check our site",
    "unlock secret deals": "access exclusive savings",
    "secret gift": "surprise reward",
    "selected for you": "tailored for you"
}

    for word in found_words:
        if word in safe_replacements:
            pattern = re.compile(re.escape(word), re.IGNORECASE)
            content = pattern.sub(safe_replacements[word], content)
    return content

def spam_score(content, spam_words):
    found = find_spam_words(content, spam_words)
    score = min(len(found) * 10, 100)
    return score, found
