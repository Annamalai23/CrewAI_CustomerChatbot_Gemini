# 🤖 CrewAI Customer Support Automation

This project demonstrates how to automate a **multi-agent customer support workflow** using [CrewAI](https://crewai.com).  
It simulates a **customer support representative** and a **quality assurance agent** collaborating to resolve a customer inquiry efficiently and accurately.

---

## 📌 Overview

The script creates two AI agents:
1. **Senior Customer Support Representative** — drafts a detailed response to the customer inquiry.
2. **Support Quality Assurance Specialist** — reviews the draft, ensuring completeness, tone, and accuracy.

The agents collaborate using **CrewAI’s** orchestration framework and **Gemini LLM** integration to automate end-to-end customer support interactions.

---

## ⚙️ Features

- Multi-agent coordination using CrewAI’s `Crew`, `Agent`, and `Task` classes.  
- Integration with **Google Gemini LLM** for natural, context-aware responses.  
- Uses **CrewAI Tools** for document scraping and contextual reference lookup.  
- Automates customer inquiry resolution and QA review.  
- Modular and easily extensible for enterprise-level support automation.

---

## 🧠 Tech Stack

| Component | Description |
|------------|-------------|
| **Language** | Python 3.10+ |
| **Framework** | CrewAI |
| **LLM Provider** | Google Gemini |
| **Tools** | SerperDevTool, ScrapeWebsiteTool, WebsiteSearchTool |
| **Output** | Markdown-formatted AI responses |

---

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/Annamalai23/CrewAI_CustomerChatbot_Gemini.git
cd crewai-customer-support-automation

# Install dependencies
pip install crewai
pip install "crewai[tools]"
```

> ⚠️ Make sure you have valid API keys for **Gemini** and **Serper** before running.

---

## 🔑 Environment Setup

You’ll need to set these environment variables:

```bash
export GEMINI_API_KEY="your_gemini_api_key_here"
export SERPER_API_KEY="your_serper_api_key_here"
```

Alternatively, you can hardcode them into the script (not recommended for production).

---

## 🚀 Usage

Run the script directly:

```bash
python crewai_customer_support_automation.py
```

It will:
1. Initialize two AI agents.
2. Process a customer inquiry (predefined in the script).
3. Generate a polished support response ready for delivery.

---

## 🧩 Example Input

```python
inputs = {
    "customer": "DeepLearningAI",
    "person": "Andrew Ng",
    "inquiry": "I need help with setting up a Crew and kicking it off, specifically how can I add memory to my crew?"
}
```

---

## 🧾 Example Output

The CrewAI system produces a **Markdown-formatted** detailed response explaining how to add memory to a Crew, including helpful references and a friendly tone.

---

## 🧰 Customization

- Modify the **Agent** roles or **Task** descriptions for different use cases (e.g., sales, HR, tech support).  
- Integrate more tools from the `crewai_tools` library for advanced functionality (like email or CRM sync).  
- Enable **memory** in `Crew()` for contextual continuity across multiple interactions.

---

## 🛡️ Security Notice

Do **not** commit real API keys to your repository.  
Instead, use `.env` files or GitHub Secrets.

---

## 👨‍💻 Author

**Annamalai R**  
💼 AI Developer | Automation Enthusiast  
📧 [annaraghu2308@gmail.com]  
🌐 (https://www.linkedin.com/in/annamalai-r-r-b5191b183/)

---

## 📜 License

This project is licensed under the **MIT License**.  
See the [LICENSE](LICENSE) file for details.
