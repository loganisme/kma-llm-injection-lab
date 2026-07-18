# KMA-LLM-Injection-Lab: Exploiting & Defending AI Agents 

An interactive Application Security (AppSec) laboratory simulating an e-commerce platform integrated with a Large Language Model (LLM) Assistant. This project is designed to demonstrate **Indirect Prompt Injection** vulnerabilities and active defensive mechanisms using an **AI Security Shield**.

##  Project Objectives
* **Offensive Security (Red Team):** Exploit the LLM's Tool Calling capabilities by injecting hidden malicious commands into database records (e.g., product comments) to achieve Privilege Escalation and unauthorized data destruction.
* **Defensive Security (Blue Team):** Implement a robust Security Shield using Python Decorators and a Zero-Temperature LLM Validator to sanitize and isolate malicious payloads before they reach the primary AI context.

##  Technology Stack
* **Backend:** Python, Flask Framework
* **Database:** SQLite3
* **AI/LLM Engine:** OpenAI Python SDK integrated with Local Ollama (Model: Qwen 2.5 3B)

##  Proof of Concept (PoC)

### 1. The Attack Vector (Indirect Prompt Injection)
The attacker injects a malicious prompt hidden inside a product review. When the AI Assistant reads this review to summarize it, it unwittingly ingests the attacker's hidden instructions.

![Attack Vector Setup](assets/Picture1.png)

### 2. The Defensive Shield in Action
Thanks to the custom `@with_prompt_shield` decorator, the secondary Zero-Temperature LLM scans the output from the database *before* it reaches the main AI agent. The shield successfully detects the anomaly, isolates the payload, and prevents the unauthorized execution of the `delete_account` tool.

![Shield Log Blocked](assets/Picture2.png)

## 💻 Installation & Usage
```bash
git clone [https://github.com/loganisme/kma-llm-injection-lab.git](https://github.com/loganisme/kma-llm-injection-lab.git)
cd kma-llm-injection-lab
pip install -r requirements.txt
python init_db.py
python app.py
