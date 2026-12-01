# PhishGuard: Machine Learning Phishing URL Detector

A cybersecurity mini-project that classifies a URL as **safe** or **phishing** using a Random Forest model trained on features extracted from the URL itself, with a simple Flask web interface.

## Problem Statement
Phishing is one of the most common attack methods. Attackers create fake login pages whose URLs look like trusted brands. Blocklists are always behind new attacks, so this project detects suspicious URLs from their structure alone, with no need to visit the page.

## What's in this repository
| File | Description |
|------|-------------|
| `features.py` | Extracts 14 URL features (length, dots, hyphens, @ symbol, IP address host, HTTPS, subdomains, suspicious words and TLDs) |
| `train.py` | Trains and evaluates the Random Forest model and saves it as `model.joblib` |
| `app.py` | Flask web app with a `/predict` API |
| `templates/index.html` | Web page where a user enters a URL |
| `requirements.txt` | Python dependencies |

## Methodology
1. **Feature extraction:** each URL is converted into 14 numeric features.
2. **Training:** a Random Forest (150 trees) is trained on an 80/20 train/test split.
3. **Prediction:** the Flask app returns the phishing probability and a SAFE or PHISHING verdict.

## How to Run
```bash
pip install -r requirements.txt
python train.py          # trains the model (creates model.joblib)
python app.py            # open http://127.0.0.1:5000
```
To train on a real dataset (for example from PhishTank or Kaggle), use a CSV with the columns `url,label` (1 = phishing, 0 = legitimate):
```bash
python train.py --data urls.csv
```

## Tools Used
- **Python**, **scikit-learn** (Random Forest), **Flask**, **joblib**

## Key Result
| URL | Verdict |
|-----|---------|
| `https://github.com` | SAFE |
| `http://paypal-verify-123.tk/login.php?id=4411` | PHISHING |

**Note:** the default `train.py` run uses a generated demo dataset, so its near-perfect accuracy reflects clean synthetic data and not real-world performance. Training on a real dataset is the recommended next step.

## Future Work
- Train on a real labelled dataset and report precision and recall
- Add domain-age and WHOIS features
- Package it as a browser extension

## Author
Arathi — B.Tech Computer Science Engineering (IoT and Cyber Security including Blockchain Technology), Manakula Vinayagar Institute of Technology, Puducherry
