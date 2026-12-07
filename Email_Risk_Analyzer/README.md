# Email Risk Analyzer

## Project Overview
Email Risk Analyzer is a beginner-friendly Python cybersecurity project that identifies suspicious email messages using rule-based analysis.

It checks email content and URLs for common phishing warning signs and assigns a risk score with a Low, Medium, or High classification.

## Features
- Analyzes email text.
- Detects urgent or threatening language.
- Identifies possible requests for sensitive information.
- Detects attachment and download references.
- Extracts URLs using regular expressions.
- Detects shortened URLs.
- Identifies links containing raw IP addresses.
- Detects possible brand impersonation.
- Generates a CSV report.

## Technologies Used
- Python 3
- CSV module
- Regular Expressions (re)
- URL parsing (urllib)
- IP address validation (ipaddress)
- Difflib for domain similarity

## Project Structure

```text
Email_Risk_Analyzer/
├── email_risk_analyzer.py
├── sample_emails.csv
├── brands_and_shorteners.txt
├── results.csv
├── README.md
└── screenshots/
```

