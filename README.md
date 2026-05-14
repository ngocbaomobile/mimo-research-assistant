# MiMo Research Assistant (MiMo-RA) 🚀

[![Powered by MiMo](https://img.shields.io/badge/Powered%20by-MiMo%20V2.5%20Pro-blue.svg)](https://mimo.xiaomi.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

**MiMo Research Assistant** is an advanced AI-driven agent designed to perform deep web research, synthesize information, and provide comprehensive reports directly via Telegram. Built specifically to leverage the high-context and reasoning capabilities of the **MiMo V2.5 Pro** LLM.

---

## 🌟 Key Features

- **Agentic Workflows**: Multi-step reasoning for complex research queries.
- **Real-time Web Search**: Integrated with DuckDuckGo and Jina Reader for up-to-date information.
- **MiMo-Powered Analysis**: Specialized prompts optimized for MiMo's 128k+ context window.
- **Telegram Interface**: Seamless interaction via mobile or desktop.
- **Exportable Reports**: Generates structured Markdown or PDF research summaries.

---

## 🏗 Architecture

```mermaid
graph TD
    User((User)) -->|Telegram Message| Bot[Telegram Bot Interface]
    Bot -->|Query| Agent[MiMo Research Agent]
    Agent -->|Search Request| Tools[Web Search Tools]
    Tools -->|Scraped Data| Agent
    Agent -->|Synthesize| MiMo[MiMo V2.5 Pro API]
    MiMo -->|Refined Report| Agent
    Agent -->|Response| Bot
    Bot -->|Final Report| User
```

---

## 🚀 Quick Start

### 1. Prerequisites
- Python 3.10 or higher
- MiMo API Key (Plan: Pro/Standard)
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))

### 2. Installation
```bash
git clone https://github.com/your-username/mimo-research-assistant.git
cd mimo-research-assistant
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory:
```env
MIMO_API_KEY=your_mimo_key_here
TELEGRAM_BOT_TOKEN=your_telegram_token_here
TAVILY_API_KEY=optional_search_enhancer
```

### 4. Run the Assistant
```bash
python main.py
```

---

## 🛠 Roadmap & MiMo Integration

- [x] Basic Agentic Search Workflow.
- [x] Telegram Bot integration.
- [ ] **Phase 2**: Deep Integration with MiMo V2.5 Pro "Reasoning" tokens for complex scientific papers.
- [ ] **Phase 3**: Vector DB (ChromaDB) for long-term research memory.
- [ ] **Phase 4**: Vision-to-Research (Analyze charts/images using MiMo Vision).

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. This project is part of the MiMo Developer Ecosystem.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
