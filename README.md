# 🦅 IDOR Automator
> **Advanced Intelligent IDOR Discovery & Analysis Tool**

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)]()
[![CLI](https://img.shields.io/badge/Interface-Rich%20CLI-purple.svg)]()

---

## 📖 Overview
**IDOR Automator** is a next-generation security tool designed to automate the discovery of **Insecure Direct Object Reference (IDOR)** vulnerabilities. Unlike traditional fuzzers, it uses **Pattern Recognition** and **Smart Mutations** to detect authorization flaws without blind brute-forcing.

It analyzes ID patterns (Integer, UUID, Hash, etc.), generates context-aware mutations, and compares responses using fuzzy logic validation to identify true positives with high accuracy.

---

## ✨ Key Features
| Feature | Description |
| :--- | :--- |
| 🧠 **Smart Pattern Detection** | Auto-detects Sequential, UUID, Base64, Hex, and Hash IDs. |
| 🧬 **Mutation Engine** | Generates targeted payloads (Increment, Decrement, Bit-flips, Encoding). |
| 🔍 **Deep Analysis** | Uses **Levenshtein Distance** & Status Code analysis to spot subtle differences. |
| 📊 **Professional Reporting** | Generates detailed **PDF Proof-of-Concept** reports automatically. |
| 🛡️ **Auth Profile Switching** | Supports Bearer Tokens, Cookies, and Multi-user simulation. |

---

## 🚀 Installation

### Prerequisites
- Python 3.11+
- `pip`

### Quick Start
```bash
# 1. Clone the repository
git clone https://github.com/your-repo/idor-automator.git
cd idor-automator

# 2. Install dependencies
pip install -r requirements.txt
```

---

## 🛠️ Usage

### Basic Scan
Scan a target endpoint by providing a valid ID and an Authorization token.
```bash
python main.py --url "https://api.target.com/v1/users/{ID}" --id 1001 --auth "eyJhbGciOi..."
```

### Advanced Options
```bash
python main.py \
  --url "https://lab.portswigger.net/profile?id={ID}" \
  --id 50 \
  --method GET \
  --config config.yaml
```

### Configuration (`config.yaml`)
Customize your scan settings, timeouts, and thresholds.
```yaml
detection:
  similarity_threshold: 0.95
reporting:
  format: "pdf"
```

---

## 📸 Screenshots
*(Add screenshots of the tool running in the terminal here)*

---

## 📊 Report Example
The tool generates a PDF report in the `reports/` directory containing:
- **Vulnerable URLs**
- **Mutation Payloads**
- **Status Codes & Diff Analysis**

---

## ⚠️ Disclaimer
> [!WARNING]
> This tool is intended for **legal security testing only**. Usage of IDOR Automator for attacking targets without prior mutual consent is illegal. The developers assume no liability and are not responsible for any misuse or damage caused by this program.

---

<p align="center">
  Made with ❤️ by <a href="#">IronSteel</a>
</p>
