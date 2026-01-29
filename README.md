# 🍽️ MenuCraft AI

**MenuCraft AI** is an AI-powered restaurant and menu generator built using **Python** and **Streamlit**.  
It generates a complete restaurant concept — including name, tagline, and signature menu — based on the selected cuisine.

🎊 Boom! Every restaurant generation comes with a smooth success animation for a delightful user experience.

---

## 🚀 Features

- 🍳 AI-generated restaurant name & tagline
- 📋 Signature menu generation
- 🌍 Multiple cuisine options
- 🎨 Modern UI with custom CSS animations
- 🎊 “Boom!” success animation (no balloons)
- 🧠 Clean, modular project structure
- 🔐 Secure API key handling via `.env`

---

## 🗂️ Project Folder Structure



MENUECRAFT AI/
│
├── app/
│ ├── pycache/
│ │
│ ├── core/
│ │ ├── pycache/
│ │ ├── init.py
│ │ ├── chains.py
│ │ ├── prompts.py
│ │ └── restaurant.py # AI restaurant generation logic
│ │
│ ├── ui/
│ │ ├── pycache/
│ │ ├── init.py
│ │ ├── components.py # UI components
│ │ └── layout.py # Page layout & headers
│ │
│ ├── utils/
│ │ ├── pycache/
│ │ ├── init.py
│ │ ├── cleaners.py
│ │ └── validators.py
│ │
│ ├── init.py
│ ├── config.py # App & API configuration
│ └── main.py # Streamlit entry point
│
├── venv/ # Virtual environment
├── .env # Environment variables (API keys)
├── .gitignore
├── README.md
└── OUTLINE # Project notes / outline


---

## ⚙️ Tech Stack

- **Python 3.9+**
- **Streamlit** – UI framework
- **Requests** – API communication
- **JSON** – Structured AI output
- **LLM API (Canopy / OpenAI-compatible)**

---

## 🔐 Environment Setup

### 1️⃣ Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate

2️⃣ Install Dependencies
pip install streamlit requests python-dotenv

3️⃣ Configure Environment Variables

Create a .env file in the root directory:

CANOPY_API_KEY=your_api_key_here
CANOPY_BASE_URL=https://api.canopy.ai/v1/chat/completions
DEFAULT_MODEL=gpt-4o-mini
DEFAULT_TEMPERATURE=0.7

▶️ Run the Application
streamlit run app/main.py


The app will open automatically in your browser 🚀

🧠 How It Works

User selects a cuisine from the sidebar

A structured prompt is created in core/prompts.py

API call is handled in core/restaurant.py

Model returns pure JSON

JSON is validated and parsed

UI displays:

Restaurant name

Tagline

Signature menu

🎊 Boom animation appears on success

📦 Example Output
{
  "restaurant_name": "Spice Haven",
  "tagline": "Where tradition meets taste",
  "menu": [
    "Chicken Biryani",
    "Beef Karahi",
    "Seekh Kebab",
    "Butter Naan",
    "Chicken Handi",
    "Raita",
    "Kheer",
    "Mint Lemonade"
  ]
}

🔮 Future Enhancements

📄 Export menu as PDF

🖼️ AI-generated restaurant logos

💾 Save generated restaurants history

🌐 Multi-language support

🤖 RAG-based menu generation

👩‍🍳 Author

Misha Noor
AI & Python Developer
Learning by building real-world AI projects 🚀

📜 License

This project is intended for learning and personal use.