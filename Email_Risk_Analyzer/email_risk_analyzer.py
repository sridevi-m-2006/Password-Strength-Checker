
import csv
import re
import ipaddress
from difflib import SequenceMatcher
from urllib.parse import urlparse

URGENT_WORDS = [
    "urgent", "immediately", "account suspended",
    "suspended", "blocked", "act now",
    "verify now", "expires"
]

SENSITIVE_WORDS = [
    "password", "otp", "bank details",
    "card details", "account number",
    "pin", "passcode"
]

URL_PATTERN = r"https?://[^\s\"'<>()]+"

SHORTENERS = [
    "bit.ly", "tinyurl.com", "t.co", "is.gd"
]

BRANDS = {
    "paypal": "paypal.example",
    "amazon": "amazon.example",
    "microsoft": "microsoft.example",
    "google": "google.example"
}

# Explicit fictional lookalike examples
LOOKALIKES = [
    "paypa1.example",
    "amaz0n.example",
    "micros0ft.example",
    "googIe.example"
]


def analyze_email(email):

    score = 0
    reasons = []
    text = email.lower()

    # Check urgent language
    urgent_found = any(word in text for word in URGENT_WORDS)

    if urgent_found:
        score += 3
        reasons.append("Urgent or threatening language detected.")

    # Check whether sensitive information is actually requested
    request_pattern = (
        r"\b(send|share|provide|enter|submit|confirm|"
        r"reply with|type|verify)\b.{0,60}\b("
        + "|".join(map(re.escape, SENSITIVE_WORDS))
        + r")\b"
        r"|\b("
        + "|".join(map(re.escape, SENSITIVE_WORDS))
        + r")\b.{0,40}\b(required|needed|confirm|verify)\b"
    )

    sensitive_request = re.search(request_pattern, text)

    # Avoid flagging clear safety warnings
    safe_warning = re.search(
        r"\b(never|do not|don't|will not|won't)\b"
        r".{0,50}\b(password|otp|pin|passcode)\b",
        text
    )

    if sensitive_request and not safe_warning:
        score += 4
        reasons.append(
            "Possible request for sensitive information detected."
        )

    # Check attachment references
    if re.search(
        r"\b(attachment|attached|download the file|invoice attached)\b",
        text
    ):
        score += 2
        reasons.append("Attachment or download reference detected.")

    # Extract and clean URLs
    raw_links = re.findall(URL_PATTERN, email)

    links = [
        link.rstrip(".,!?;:")
        for link in raw_links
    ]

    for link in links:

        domain = urlparse(link).hostname

        if not domain:
            continue

        domain = domain.lower()

        if domain in SHORTENERS:
            score += 4
            reasons.append("URL shortener detected: " + domain)

        # Check raw IP addresses
        try:
            ipaddress.ip_address(domain)
            score += 3
            reasons.append(
                "Link uses a raw IP address: " + domain
            )
        except ValueError:
            pass

        # Check known fictional brand domains
        for brand, official_domain in BRANDS.items():

            if domain == official_domain:
                continue

            # Explicit lookalike list
            if domain in LOOKALIKES:
                score += 4
                reasons.append(
                    "Possible brand impersonation detected: " + domain
                )
                break

            # Check similar domain spelling
            similarity = SequenceMatcher(
                None, brand, domain.split(".")[0]
            ).ratio()

            if brand in domain or similarity >= 0.80:
                score += 4
                reasons.append(
                    "Possible brand impersonation detected: " + domain
                )
                break

    # Remove duplicate reasons
    reasons = list(dict.fromkeys(reasons))

    # Classify risk
    if score >= 6:
        label = "High"
    elif score >= 3:
        label = "Medium"
    else:
        label = "Low"

    if not reasons:
        reasons.append(
            "No configured phishing warning signs detected."
        )

    return score, label, reasons, links


# Main program
print("=" * 55)
print("             EMAIL RISK ANALYZER")
print("=" * 55)

results = []

with open(
    "sample_emails.csv", "r", encoding="utf-8-sig", newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        email_id = row["id"]
        email_text = row["email_text"]

        score, label, reasons, links = analyze_email(email_text)

        print("\nEmail ID:", email_id)
        print("Risk Score:", score)
        print("Risk Label:", label)
        print("Extracted Links:", links)

        print("Warning Reasons:")
        for reason in reasons:
            print("-", reason)

        print("-" * 55)

        results.append({
            "id": email_id,
            "risk_score": score,
            "label": label,
            "reasons": "; ".join(reasons),
            "expected_label": row["expected_label"]
        })


# Save results
with open(
    "results.csv", "w", newline="", encoding="utf-8"
) as file:

    fields = [
        "id", "risk_score", "label",
        "reasons", "expected_label"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)


print("\nAnalysis completed successfully!")
print("Results saved to results.csv")
