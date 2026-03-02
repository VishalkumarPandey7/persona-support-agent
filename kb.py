import cohere
import numpy as np
import os
from dotenv import load_dotenv

load_dotenv()

co = cohere.Client(os.getenv("COHERE_API_KEY"))

# ================== KNOWLEDGE BASE ==================

kb_data = [

    # -------- ACCOUNT --------
    {"id": 1, "category": "login_issue",
     "tags": ["login", "signin", "password", "account locked"],
     "content": "If you're unable to log in, ensure your credentials are correct. After multiple failed attempts, the account may be temporarily locked."},

    {"id": 2, "category": "password_reset",
     "tags": ["forgot password", "reset"],
     "content": "To reset your password, click on 'Forgot Password' and follow the instructions sent to your registered email."},

    {"id": 3, "category": "2fa_issue",
     "tags": ["2fa", "otp"],
     "content": "If you are not receiving OTP, ensure your registered phone number has proper network connectivity."},

    # -------- TECHNICAL --------
    {"id": 4, "category": "app_crash",
     "tags": ["crash", "freeze", "not responding"],
     "content": "App crashes may occur due to low memory, outdated version, corrupted cache, or incompatible OS version."},

    {"id": 5, "category": "server_error",
     "tags": ["500 error", "internal error"],
     "content": "A 500 Internal Server Error may occur due to temporary backend issues. Please try again later."},

    {"id": 6, "category": "timeout_issue",
     "tags": ["timeout", "slow"],
     "content": "Our system has a timeout limit of 30 seconds per request to prevent overload."},

    {"id": 7, "category": "performance_issue",
     "tags": ["slow", "lag"],
     "content": "Slow performance may be caused by unstable internet connection or high server load."},

    {"id": 8, "category": "database_error",
     "tags": ["database", "db error"],
     "content": "Database errors may occur due to failed queries or connection pool exhaustion."},

    {"id": 9, "category": "api_failure",
     "tags": ["api failure", "endpoint down"],
     "content": "API failures may occur due to expired tokens or exceeded rate limits."},

    {"id": 10, "category": "cache_issue",
     "tags": ["cache", "stale data"],
     "content": "Clearing cache may resolve issues caused by outdated stored responses."},

    # -------- BILLING --------
    {"id": 11, "category": "refund_policy",
     "tags": ["refund", "money back"],
     "content": "Refund requests are processed within 5-7 business days after verification."},

    {"id": 12, "category": "payment_failed",
     "tags": ["payment failed"],
     "content": "Payment failures may occur due to insufficient balance or bank-side restrictions."},

    {"id": 13, "category": "subscription_plan",
     "tags": ["subscription", "upgrade"],
     "content": "Enterprise plans include SLA guarantees, priority support, and higher API rate limits."},

    # -------- SECURITY --------
    {"id": 14, "category": "data_security",
     "tags": ["security", "encryption"],
     "content": "All user data is encrypted at rest and in transit using industry-standard protocols."},

    {"id": 15, "category": "unauthorized_access",
     "tags": ["hacked", "unauthorized"],
     "content": "If you suspect unauthorized access, reset your password immediately and enable two-factor authentication."},

    # -------- ENTERPRISE --------
    {"id": 16, "category": "sla_info",
     "tags": ["sla", "uptime"],
     "content": "Our enterprise SLA guarantees 99.9% uptime with dedicated monitoring and support."},

    {"id": 17, "category": "compliance",
     "tags": ["gdpr", "compliance"],
     "content": "Our systems comply with major data protection regulations including GDPR."}
]

# ================== BATCH EMBEDDINGS ==================

texts = []

for item in kb_data:
    text = item["category"] + " " + " ".join(item["tags"]) + " " + item["content"]
    texts.append(text)

response = co.embed(
    texts=texts,
    model="embed-english-light-v3.0",
    input_type="search_document"   # REQUIRED for v3 models
)

kb_embeddings = np.array(response.embeddings)

# ================== RETRIEVAL FUNCTION ==================

def retrieve_kb(query):

    query_embedding = co.embed(
        texts=[query],
        model="embed-english-light-v3.0",
        input_type="search_query"   # REQUIRED for query
    ).embeddings[0]

    similarities = np.dot(kb_embeddings, query_embedding)

    best_match_index = np.argmax(similarities)

    return kb_data[best_match_index]["content"]