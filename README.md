Here’s a **README.md** you can include in your project folder so it runs smoothly on any fresh computer — fully aligned with your assessment requirements 👇  

---

# 🌤 WeatherCompare CLI  
A command-line tool built by **Abdullah Malik Sher** (Data Engineer) that compares real-time weather data across multiple cities using the **WeatherAPI.com** public API.  
It demonstrates robust handling of slow APIs, API errors, and invalid user input — exactly as required in the *Public API Consumer* assessment.

---

## 🚀 Features
- Compare weather between multiple cities in one command.  
- Handles:
  - Slow API responses (with retry and backoff).  
  - API errors (invalid key, bad request, network issues).  
  - User mistakes (misspelled or invalid city names).  
- Displays results in a clean, color-coded table using `rich`.  
- Shows progress messages while fetching data.  
- Only displays the table if **all city requests succeed**.

---

## 🧩 Requirements
- **Python 3.10+**
- **pip** (Python package manager)
- Internet connection
- A free **WeatherAPI.com** key

---

## ⚙️ Installation
On a fresh machine:

```bash
# 1. Clone the repository
git clone https://github.com/4-Abdullah/Dev-Weekends.git

# 2. Install dependencies
pip install requests rich
```

---

## 🔑 Setting Up Your API Key
1. Go to [WeatherAPI Dashboard](https://www.weatherapi.com/my).  
2. Log in or create a free account.  
3. Copy your API key from the dashboard.  
4. Set it up in your environment:

### Option 1 — Environment Variable (recommended)
```bash
# Linux / macOS
export WEATHERAPI_KEY="your_api_key_here"

# Windows (PowerShell)
setx WEATHERAPI_KEY "your_api_key_here"
```

### Option 2 — Pass Directly in Command
```bash
python weathercli.py compare Lahore Karachi --key your_api_key_here
```
---

