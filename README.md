# 🌤️ AI Weather Agent

An AI-powered weather agent built with **LangChain**, **LangGraph**, and **Groq LLM** that fetches real-time weather data using the OpenWeatherMap API.

---

## 📁 Project Structure

```
AI_Weather_Agent/
├── .venv/               # Virtual environment
├── .env                 # API keys (keep secret)
├── .gitignore           # Git ignore rules
├── .python-version      # Python version pin
├── main.py              # Main agent code
├── pyproject.toml       # Project dependencies
├── README.md            # This file
└── uv.lock              # Dependency lock file
```

---

## 🚀 Features

- Real-time weather data using OpenWeatherMap API
- AI agent powered by Groq LLM
- Built with LangChain + LangGraph (modern approach)
- Clean tool-based architecture

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| `Python 3.13` | Programming language |
| `uv` | Package manager |
| `LangChain` | Agent framework |
| `LangGraph` | Agent execution |
| `langchain-groq` | Groq LLM integration |
| `OpenWeatherMap API` | Real-time weather data |
| `python-dotenv` | Environment variable management |

---

## ⚙️ Setup & Installation

### 1. Clone or open the project
```bash
cd AI_Weather_Agent
```

### 2. Create virtual environment
```bash
uv venv
```

### 3. Install dependencies
```bash
uv add langchain langchain-groq langgraph python-dotenv requests
```

### 4. Set up API keys in `.env`
```env
GROQ_API_KEY=your_groq_api_key_here
OPENWEATHERMAP_API_KEY=your_openweathermap_api_key_here
```

---

## 🔑 Getting API Keys

- **Groq API Key** → [console.groq.com](https://console.groq.com)
- **OpenWeatherMap API Key** → [openweathermap.org](https://openweathermap.org/api)

---

## ▶️ Run the Agent

```bash
uv run main.py
```

---

## 💡 Example Output

```
Response from Alex: The current temperature in Mumbai is 34.99°C.
```

---

## 📦 Dependencies (`pyproject.toml`)

```toml
dependencies = [
    "langchain>=1.2.15",
    "langchain-groq>=1.1.2",
    "langgraph>=0.3.0",
    "python-dotenv>=1.2.2",
    "requests>=2.33.1",
]
```

---

## 📝 How It Works

1. User sends a weather query
2. Groq LLM decides to call the `get_temperature` tool
3. Tool fetches real data from OpenWeatherMap API
4. LLM formats and returns the response

---

## ⚠️ Important Notes

- Never commit your `.env` file — keep API keys secret
- Use `uv add <package>` to install new dependencies
- Use `uv run main.py` to run the project

---

## 👤 Author

Built from scratch as part of learning AI Agents with LangChain.
