## ⚖️ Kiro Week 6 – The Referee

### AI API Decision Referee (Gemini-powered)

This project is built for **Kiro Challenge – Week 6: The Referee**.

Instead of providing a single answer, this tool **compares multiple options, explains trade-offs, and helps users make informed decisions** — just like a real technical referee.

---

## 🧠 Problem Statement

Most AI tools and assistants provide **one final recommendation**, forcing users to blindly consume answers.

In real-world engineering decisions, users must choose between multiple options while considering trade-offs such as:

* Cost
* Scalability
* Reliability
* Ecosystem maturity
* Model availability

The real challenge is **decision-making**, not information access.

---

## 💡 Solution Overview

This project implements a **Referee-style decision support tool** that:

* Compares **Gemini API vs OpenAI API**
* Explains **pros, cons, risks, and best-fit scenarios**
* Highlights **key trade-offs**
* Provides a **context-aware recommendation with reasoning**

The tool uses a **live Gemini model** (via the Google GenAI SDK) to dynamically reason based on user constraints and return **structured JSON output**, which is then rendered in a clean, developer-friendly UI.

---

## ⚖️ Why This Is a “Referee” (Not a Chatbot)

Unlike chatbots, this tool:

✔ Never gives a single unqualified answer
✔ Always shows multiple options
✔ Makes trade-offs explicit
✔ Helps users **choose**, not just read

This directly aligns with the **Week 6 challenge objective**.

---

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **AI Reasoning:** Google Gemini (google-genai SDK)
* **Frontend:** HTML + CSS (tech-savvy dashboard UI)
* **Configuration:** Environment variables via `.env`
* **Version Control:** Git + GitHub

---

## 📁 Project Structure

```
kiro-week6-referee/
├── .kiro/
│   ├── problem.md
│   ├── approach.md
│   ├── tradeoffs.md
│   └── kiro-notes.md
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── app.py
├── referee.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🔐 Environment Setup

This project uses **environment variables** for API keys.

### 1️⃣ Create `.env` file

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

> ⚠️ `.env` is ignored by Git and should never be committed.

### 2️⃣ Install dependencies

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3️⃣ Run the app

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 🧪 Example Use Cases

Try inputs like:

* `Low budget startup needing multimodal AI`
* `Enterprise SaaS requiring stable tooling and scale`
* `AI research app focused on reasoning`

Each input produces **different trade-offs and recommendations**.

---

## 🧩 Real-World Trade-offs Demonstrated

* **Model capability vs availability**
* **Cost vs ecosystem maturity**
* **Live AI reasoning vs reliability**
* **Novelty vs stability**

These trade-offs are explicitly documented in the `.kiro/tradeoffs.md` file.

---

## ⚡ How Kiro Helped

Kiro accelerated development by:

* Reframing the solution from a static comparison to a **decision referee**
* Making trade-offs explicit instead of implicit
* Encouraging real-world constraints handling (API limits, model availability)
* Improving architectural clarity and reasoning flow

Details are documented in `.kiro/kiro-notes.md`.

---

## 📌 Submission Notes

* ✅ `.kiro` directory included at root
* ✅ Public GitHub repository
* ⏳ AWS Builder Center blog (linked separately in submission dashboard)

---

## 🏁 Final Note

This project demonstrates how AI can be used **not to replace decisions**, but to **support better decision-making**.

That is the core idea behind **Kiro Week 6 – The Referee**.

