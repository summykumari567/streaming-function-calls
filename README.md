# 🚀 Streaming Function Calling with Partial JSON Parsing

## 📌 Overview

This project demonstrates **streaming function calling with partial JSON parsing** using LLMs.

It:

* Streams tool/function calls from LLM responses
* Accumulates partial JSON arguments in real-time
* Parses incomplete JSON safely
* Provides live updates for UI or downstream systems

👉 Useful for building real-time AI applications with dynamic tool execution.

---

## 🧠 How It Works

1. **User Query**

   * Example: “What’s the weather in Chennai?”

2. **Streaming Response**

   * LLM streams function/tool calls

3. **Partial JSON Accumulation**

   * Arguments arrive in chunks

4. **Partial Parsing**

   * Parse incomplete JSON safely

5. **Live Callback**

   * Emit partial updates

---

## 📂 Project Structure

```bash id="x2p9k4"
streaming-function-calls/
│── main.py        # Entry point
│── stream.py      # Streaming logic
│── tools.py       # Tool definitions
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash id="m7q3r1"
pip install -r requirements.txt
```

---

## ▶️ Run Project

```bash id="k8n2p5"
python main.py
```

---

## 🧪 Example Output

```bash id="v4x6z2"
[Partial Update] Tool 0: {'city': 'Chen'}
[Partial Update] Tool 0: {'city': 'Chennai'}

Final Tool Calls:
{'0': {'name': 'get_weather', 'args': '{"city":"Chennai"}'}}
```

---

## 🧠 Real Use Case

If you're building:

* AI chat apps
* Real-time dashboards
* Streaming assistants

👉 This system helps:

* Show live tool arguments
* Improve UX with real-time updates
* Handle streaming safely

---

## 🛠️ Tech Stack

* Python
* OpenAI API
* partial-json-parser

---

## 🔥 Future Improvements

* ⚡ Handle multiple parallel tool calls
* 🔄 Backpressure & throttling
* 🌐 FastAPI streaming endpoints
* 🌦️ Real API integration (weather, DB, etc.)
* 📊 UI dashboard for live updates

---

## 💡 Key Idea

> Stream → Accumulate → Parse → Update (in real-time)

---

## 📜 License

MIT License
