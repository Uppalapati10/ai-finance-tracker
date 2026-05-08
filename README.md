# 💰 AI Finance Tracker

An AI-powered personal finance tracking system that extracts transaction details from receipt images using OCR and stores structured expense data through a FastAPI backend.

Users can upload receipts through a Telegram bot, automatically process transactions, and view analytics summaries.

---

# 🚀 Features

- 📸 Receipt image upload
- 🔍 OCR text extraction using Tesseract
- 🧠 AI-style transaction parsing
- 💾 SQLite database storage
- 📊 Expense analytics API
- 🤖 Telegram bot integration
- ⚠️ Duplicate receipt detection
- 🏪 Merchant normalization

---

# 🏗️ Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Tesseract OCR
- Telegram Bot API

---

# 📂 Project Structure

```bash
ai-finance-tracker/
│
├── backend/
├── bot/
├── finance.db
├── .env
├── README.md
└── requirements.txt
```

---

# ⚙️ Setup Instructions

## 1. Clone Repository

```bash
git clone <your_repo_url>
cd ai-finance-tracker
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create `.env`

```env
OPENAI_API_KEY=your_key
DATABASE_URL=sqlite:///./finance.db
TELEGRAM_BOT_TOKEN=your_token
```

---

## 5. Initialize Database

```bash
python -m backend.db.init_db
```

---

## 6. Start Backend

```bash
uvicorn backend.main:app --reload
```

---

## 7. Start Telegram Bot

```bash
python bot/telegram_bot.py
```

---

# 📊 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/api/upload-receipt/` | POST | Upload receipt |
| `/api/transactions` | GET | View transactions |
| `/api/summary` | GET | Expense analytics |

---

# 🔮 Future Improvements

- AI-powered categorization
- Monthly spending insights
- React dashboard
- Cloud deployment
- Budget alerts
- Multi-user support

---

# 👨‍💻 Author

Built by Uppalapati