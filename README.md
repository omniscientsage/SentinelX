# SentinelX – Cyber Threat Intelligence & Phishing Analysis Platform

SentinelX is a web-based URL analysis tool designed to identify potentially suspicious URLs using URL validation, feature extraction and a rule-based risk scoring system.

The application analyzes URL characteristics and provides a risk score along with explanations of the indicators that contributed to the result.

## Features

- URL validation and normalization
- Detection of IP-based URLs
- HTTPS usage analysis
- URL length analysis
- Subdomain count analysis
- Detection of suspicious keywords
- Detection of the `@` symbol
- Rule-based risk scoring
- Low, Medium and High risk classification
- Dashboard with analysis statistics
- Analysis history stored using SQLite
- Automated tests using Pytest

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS |
| Database | SQLite |
| URL Processing | Python urllib |
| Testing | Pytest |
| Version Control | Git and GitHub |

## Project Structure

```text
SentinelX/
│
├── src/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── risk_engine.py
│   ├── url_features.py
│   └── database.py
│
├── templates/
│   ├── index.html
│   └── history.html
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_risk_engine.py
│   └── test_url_features.py
│
├── docs/
├── reports/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/omniscientsage/SentinelX.git
cd SentinelX
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open the following address in your browser:

`http://127.0.0.1:5000`

## Testing

Run the automated test suite:

```bash
python -m pytest -v
```

## Risk Classification

SentinelX uses a rule-based scoring system to estimate URL risk.

| Risk Score | Classification |
|---|---|
| 0–29 | Low |
| 30–59 | Medium |
| 60–100 | High |

The score is calculated using indicators such as URL length, IP address usage, HTTPS usage, subdomain count, suspicious keywords and special characters.

## Important Note

SentinelX is an educational cybersecurity project and currently uses static URL analysis and heuristic scoring.

It does not automatically visit submitted URLs. Its risk classification is an estimate, not a guarantee that a URL is safe or malicious.

## Project Status

The core URL analysis engine, risk scoring system, dashboard, analysis history and automated tests have been implemented.

Further improvements and enhancements are planned.

## Author

**Pranav Shetty P**

## Screenshots

### Dashboard
![SentinelX Dashboard](docs/screenshots/dashboard.png)

### URL Analysis Result
![Analysis Result](docs/screenshots/analysis-result.png)

### Analysis Details
![Analysis Details](docs/screenshots/analysis-details.png)

### Analysis History
![Analysis History](docs/screenshots/history.png)


