
# =====================================
# TASK 1: FAQ KNOWLEDGE BASE
# =====================================

# 1. FAQ Knowledge Base

faqs = [
    {
        "id": "faq-001",
        "category": "Account",
        "question": "How do I reset my password?",
        "answer": "Click 'Forgot Password' on the login page. Enter your registered email and check your inbox for a reset link valid for 24 hours.",
        "keywords": ["password", "reset", "forgot", "login"]
    },
    {
        "id": "faq-002",
        "category": "Billing",
        "question": "What is your refund policy?",
        "answer": "We offer full refunds within 30 days for unused subscriptions.",
        "keywords": ["refund", "money", "billing", "payment"]
    },
    {
        "id": "faq-003",
        "category": "Account",
        "question": "How can I change my email?",
        "answer": "Go to Profile Settings and select Edit Email.",
        "keywords": ["email", "change", "update"]
    },
    {
        "id": "faq-004",
        "category": "Technical",
        "question": "Why is my application not working?",
        "answer": "Check your internet connection and restart the application.",
        "keywords": ["app", "error", "technical", "working"]
    },
    {
        "id": "faq-005",
        "category": "Billing",
        "question": "How do I download my invoice?",
        "answer": "Go to Billing and select Download Invoice.",
        "keywords": ["invoice", "download", "payment"]
    },
    {
        "id": "faq-006",
        "category": "Shipping",
        "question": "How long does delivery take?",
        "answer": "Standard delivery takes 3-5 business days.",
        "keywords": ["shipping", "delivery", "package", "time"]
    }
]


# 2. Search FAQs by Keyword

def search_by_keyword(faqs, query):
    """Search FAQs using meaningful keywords."""

    import re

    stop_words = {
        "i", "my", "you", "your", "our", "we",
        "can", "the", "a", "an", "is", "are",
        "how", "do", "does", "did", "get", "what",
        "to", "me", "in", "of", "for", "and",
        "it", "am", "please", "would", "could",
        "should", "this", "that", "on", "with",
        "about", "when", "where", "why", "who"
    }

    query_words = set(re.findall(r"\b\w+\b", query.lower()))
    query_words -= stop_words

    # If no meaningful words remain, return no results
    if not query_words:
        return []

    results = []

    for faq in faqs:
        text = (
            faq["question"] + " " +
            faq["category"] + " " +
            " ".join(faq["keywords"])
        ).lower()

        faq_words = set(re.findall(r"\b\w+\b", text))

        hits = len(query_words & faq_words)

        if hits > 0:
            results.append((faq, hits))

    # Sort by number of matching keywords
    results.sort(key=lambda x: x[1], reverse=True)

    return [faq for faq, hits in results]


# 3. Search FAQ by ID

def get_faq_by_id(faqs, faq_id):
    """Return FAQ by ID or None."""

    for faq in faqs:
        if faq["id"].lower() == faq_id.lower():
            return faq

    return None


# 4. Search FAQs by Category

def get_faqs_by_category(faqs, category):
    """Return FAQs matching a category."""

    return [
        faq for faq in faqs
        if faq["category"].lower() == category.lower()
    ]


# 5. Demonstration and Testing

if __name__ == "__main__":

    queries = [
        "forgot my password",
        "refund",
        "weather today",
        "What are your office hours in Tokyo?"
    ]

    for query in queries:

        print("\nQuery:", query)

        results = search_by_keyword(faqs, query)

        if results:
            for faq in results:
                print(f"[{faq['category']}] {faq['question']}")
                print("->", faq["answer"])
        else:
            print("No matching FAQs found.")

    # Test FAQ by ID
    print("\n--- FAQ by ID ---")
    print(get_faq_by_id(faqs, "faq-001"))

    # Test FAQ by Category
    print("\n--- FAQs by Category: Billing ---")

    for faq in get_faqs_by_category(faqs, "Billing"):
        print(faq["question"])
