# 🔐 APIKey Validator — Inspired by keyhacks.sh

A web-based tool to validate potentially leaked API keys across dozens of services.  
Heavily inspired by [streaak/keyhacks](https://github.com/streaak/keyhacks), this project brings their `bash`-based token testing logic into a modern Flask + React interface.

---

## 🚧 Project Status

**⚠️ UNDER MAINTENANCE**  
This project is actively being improved. Expect bugs, missing logic, or placeholder behavior for certain services. Contributions, bug reports, and suggestions are welcome!

---

## ✨ Features

- ✅ Auto-run curl-based validation for API keys
- 🧠 Smart token replacement with regex & sanitization
- 📁 Loads from `apikey_test_database.json` (based on keyhacks logic)
- 🌐 REST API (`/check`, `/services`) for programmatic access
- 💻 Modern UI: React + TailwindCSS + shadcn/ui

---

## 📦 Installation

### 1. Clone the repository
```sh
git clone https://github.com/your-username/apikey-validator.git
cd apikey-validator
```

### 2. Run Flask Backend
```sh
cd backend
pip install -r requirements.txt
python app.py

# Runs on: http://localhost:5000
```

### 3. Run Next.js Frontend
```sh
cd ../frontend
npm install
npx shadcn@latest init  # if needed
npm run dev

# Runs on: http://localhost:3000
```

## 🙏 Attribution
This project was heavily inspired by: 🔗 inspired by [streaak/keyhacks](https://github.com/streaak/keyhacks)