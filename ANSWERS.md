⚙️ Installation
On a fresh machine:

# 1. Clone the repository
git clone https://github.com/4-Abdullah/Dev-Weekends.git

# 2. Install dependencies
pip install requests rich
🔑 Setting Up Your API Key
Go to WeatherAPI Dashboard.
Log in or create a free account.
Copy your API key from the dashboard.
Set it up in your environment:
Option 1 — Environment Variable (recommended)
# Linux / macOS
export WEATHERAPI_KEY="your_api_key_here"

# Windows (PowerShell)
setx WEATHERAPI_KEY "your_api_key_here"
Option 2 — Pass Directly in Command
python weathercli.py compare Lahore Karachi --key your_api_key_here
## 🧠 Usage
Compare weather between two or more cities:
```bash
python weathercli.py compare Lahore Karachi --key $WEATHERAPI_KEY
```

### Example Output
```
Fetching weather data for Lahore...
✓ Success: Data received for Lahore
Fetching weather data for Karachi...
✓ Success: Data received for Karachi
🌤 Weather Comparison
┏━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ City     ┃ Temp (°C) ┃ Humidity % ┃ Wind kph  ┃
┡━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━┩
│ Lahore   │ 34.0      │ 45         │ 12.0      │
│ Karachi  │ 30.0      │ 60         │ 15.0      │
└──────────┴───────────┴────────────┴───────────┘
```

If one city fails:
```
❌ Error: One or more city requests failed. Table not displayed.
```

---

## 🧪 Edge Case Handling
- **Slow API:** Retries with exponential backoff.  
- **Bad Input:** Detects invalid city names and shows a clear message.  
- **API Error:** Handles invalid keys, timeouts, and network issues gracefully.

---

## 🪫 Known Limitation
One city Weather or compare city weather mode
Currently supports only metric units (°C, kph).  
With more time, I’d add:
- `--unit` flag for Fahrenheit/Kelvin.  
- Local caching to reduce API calls.

---

## 🧰 Stack Choice
- **Python + Requests + Rich** → lightweight, readable, and ideal for CLI tools.  
- Avoided heavier stacks (Node.js, Java) for simplicity and speed.

---

## 🤖 AI Usage
- Used **GitHub Copilot** for CLI scaffolding.  
- Used **ChatGPT (Microsoft Copilot)** for retry logic and error handling design.  
- Modified AI output to:
  - Add exponential backoff (`time.sleep(2 ** attempt)`).
  - Restrict table display to successful requests only.

---

Would you like me to also generate the **ANSWERS.md** file next (the one with the five required questions for your submission)? It’ll match this READM
