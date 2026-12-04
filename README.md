
> 🚧 **Currently under active development**
>
> JARVIS AI is in its pre-release stage. Its architecture and capabilities are evolving as new tools and intelligent systems are developed.

# JARVIS AI

> A modular personal AI assistant inspired by J.A.R.V.I.S. from the Marvel Cinematic Universe — built to learn, reason, remember, use tools, and evolve toward a capable desktop assistant.

![Version](https://img.shields.io/badge/version-v0.3.2-AA0505?style=for-the-badge)
![Status](https://img.shields.io/badge/status-Pre--Release-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/python-3.12+-blue?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)

---

## Overview

Growing up, I was fascinated by Tony Stark's J.A.R.V.I.S. — not just because it could answer questions, but because it behaved like an intelligent system capable of reasoning, remembering, assisting, and interacting naturally.

In 2022, I built my first AI assistant, **Health AI**, a simple Python project based on hardcoded rules and conditional logic. It was not powered by large language models, but it sparked an interest in building something much more capable.

JARVIS AI is my attempt to build that vision from the ground up. It is not intended to be just another chatbot; it is a modular AI assistant project focused on understanding and implementing modern AI engineering, software architecture, memory, tool use, and intelligent automation.

The project is intentionally built piece by piece. The goal is not to build everything overnight, but to understand how intelligent assistants are engineered.

---

## Features

### AI Providers

- **Ollama** for locally hosted language models.
- **Google Gemini** for cloud-based language models.
- **Automatic provider fallback** in `auto` mode: Ollama first, then Gemini.

### Memory and Conversations

- Persistent SQLite memory.
- Memory storage, recall, and management.
- Conversation history and context management.

### Tool Framework

Current built-in tools:

- Calculator
- Time and date
- UUID generator
- Password generator
- Hash generator
- Clipboard
- System information
- File and directory operations

The framework includes a base tool abstraction, tool manager, tool catalog, and modular tool architecture.

### Terminal Interface

- Rich terminal interface.
- Colored user prompt and assistant responses.
- Startup status dashboard and rich tables.
- Structured logging.

---

## Slash Commands

Enter these commands directly at the JARVIS prompt.

| Command | Description |
|---|---|
| `/help` | Show available commands |
| `/status` | Display current system status |
| `/provider` | Show the active AI provider |
| `/model` | Show the current AI model |
| `/memory` | Show stored memories |
| `/forget` | Delete stored memories |
| `/history` | Show conversation history |
| `/tools` | Show registered tools |
| `/version` | Show version information |
| `/clear` | Clear the conversation |
| `/cls` | Clear the terminal |
| `/exit` | Exit JARVIS |

> **Note:** This table lists the commands currently documented as implemented. Commands such as `/health`, `/voice`, `/vision`, `/agents`, and `/tasks` are not presented as available until they are implemented.

---

## Architecture

At a high level, user input is handled by the assistant. Slash commands are routed to the command handler, tool requests are routed through the tool manager, and ordinary conversational requests are sent to the brain manager and selected AI provider.

```text
                         User
                           |
             +-------------+-------------+
             |                           |
        Slash commands              User requests
             |                           |
      Command Handler              Core Assistant
                                         |
                                  +------+------+
                                  |             |
                              Tool Manager   Brain Manager
                                  |             |
                              Tool Catalog   +--+------+
                                  |           |         |
                          Built-in tools   Ollama    Gemini
                                  |
                         Files / System / Utilities

                    Conversation Manager
                             |
                       SQLite Memory
```

---

## Project Structure

```text
Jarvis-AI/
├── brain/
│   ├── manager.py
│   └── providers/
├── config/
├── conversation/
├── core/
├── logs/
├── memory/
├── tools/
│   ├── core/
│   ├── filesystem/
│   ├── calculator.py
│   ├── clipboard.py
│   ├── file.py
│   ├── hash.py
│   ├── password.py
│   ├── system.py
│   ├── time.py
│   └── uuid.py
├── ui/
├── main.py
├── pyproject.toml
├── uv.lock
├── README.md
├── CHANGELOG.md
└── LICENSE
```

---

## Requirements

- Python **3.12**
- Git
- [uv](https://docs.astral.sh/uv/) for dependency and environment management
- [Ollama](https://ollama.com/) if you want to use a local model
- A Google Gemini API key if you want to use Gemini

> The repository uses `pyproject.toml` and `uv.lock` to manage dependencies. Use `uv sync` rather than `pip install -r requirements.txt`.

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/rajveerrawachat/Jarvis-AI.git
cd Jarvis-AI
```

### 2. Install uv

If uv is not already installed, follow the [official installation instructions](https://docs.astral.sh/uv/getting-started/installation/).

### 3. Create the environment and install dependencies

```bash
uv venv --python 3.12
```

Activate the environment.

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
.venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

Install the locked project dependencies:

```bash
uv sync
```

If you prefer not to activate the environment, you can run project commands through `uv run`.

---

## Configuration

Create a `.env` file in the project root.

```env
# Provider: ollama, gemini, or auto
AI_PROVIDER=auto

# Ollama
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=qwen2.5:3b

# Google Gemini
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-3.5-flash-lite

# Generation
TEMPERATURE=0.7
MAX_OUTPUT_TOKENS=2048
```

The Gemini model shown is an example configuration. Use a model ID currently available to your Google AI Studio project and check its rate limits and billing requirements. Model availability and free-tier quotas can vary.

### Configure Ollama

Install Ollama, start its local service, and download a model:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running and reachable at:

```text
http://localhost:11434
```

### Configure Gemini

1. Create or open a project in [Google AI Studio](https://aistudio.google.com/).
2. Generate an API key.
3. Add the key to `GEMINI_API_KEY` in `.env`.
4. Confirm that the configured model is available to your project and that its quota/billing settings permit requests.

**Never commit `.env` or publish API keys.** If a key appears in a log, screenshot, or public repository, revoke it and generate a replacement.

---

## Running JARVIS

With the virtual environment activated:

```bash
python main.py
```

Or run it directly through uv:

```bash
uv run python main.py
```

---

## Current Capabilities

### AI Core

- Multi-provider AI architecture.
- Ollama local model integration.
- Google Gemini API integration.
- Automatic provider fallback.

### Memory and Conversations

- Persistent SQLite memory.
- Memory service and repository.
- Conversation context and history.
- Memory management commands.

### Tool Framework

- Base tool abstraction.
- Tool manager and catalog.
- Modular tool registration and dispatch.
- JARVIS Command Language (JCL) for structured tool requests.

### Built-in Tools

| Tool | Current Functionality |
|---|---|
| Calculator | Evaluate mathematical expressions |
| Time | Retrieve current date, time, and day |
| UUID | Generate UUIDs |
| Password | Generate passwords with configurable length |
| Hash | Generate MD5, SHA-1, SHA-256, and SHA-512 hashes |
| Clipboard | Read, write, and clear clipboard content |
| System | Show operating system, Python version, machine, and processor information |
| File | List directories and read, create, write, append, rename, copy, move, and delete files; create folders |

---

## JARVIS Command Language (JCL)

JCL provides a structured syntax for tool interactions.

```text
<Action> <Resource> <Arguments>
```

### Examples

```text
read file README.md

write file notes.txt Hello World

append file notes.txt Another line

create folder Projects

copy file report.pdf Backup/

move file report.pdf Archive/

delete file temp.txt
```

### Common Aliases

| Command | Alias |
|---|---|
| `read file` | `rf` |
| `create file` | `cf` |
| `write file` | `wf` |
| `append file` | `af` |
| `rename file` | `ren` |
| `copy file` | `cp` |
| `move file` | `mv` |
| `delete file` | `df` |
| `create folder` | `md` |
| `current directory` | `pwd` |
| `list files` | `ls` |

> **Note:** Generic verbs such as `write`, `delete`, and `open` are reserved for possible future system-wide capabilities. Tool commands specify the target resource, such as `write file` or `delete file`.

---

## Troubleshooting

### Ollama Connection Failed

If JARVIS reports that it cannot connect to Ollama:

1. Confirm that Ollama is installed.
2. Start the Ollama service.
3. Check that the configured model is downloaded:

   ```bash
   ollama list
   ```

4. If necessary, download the configured model:

   ```bash
   ollama pull qwen2.5:3b
   ```

5. Confirm that `OLLAMA_HOST` matches the address where Ollama is listening.

### Gemini Returns `429 RESOURCE_EXHAUSTED`

This response indicates that the request exceeded an API quota or rate limit. It does not necessarily mean the API key is invalid.

- Check the project's usage and rate limits in [Google AI Studio](https://aistudio.google.com/).
- Verify that the configured model has quota available for your project.
- Check whether billing is required for that model or usage tier.
- Wait for the relevant quota window to reset, or use a model for which your project has available quota.

Changing the model name alone does not grant additional quota.

### JARVIS Reports That No Providers Are Available

In `auto` mode, JARVIS attempts Ollama and then Gemini. If both providers fail, check each provider independently using the troubleshooting steps above.

---

## Current Status

**Current Version:** `v0.3.2` — Pre-release

The current implementation includes:

- Modular AI architecture.
- Multi-provider support.
- Persistent SQLite memory.
- Conversation manager.
- Rich terminal interface.
- Developer slash commands.
- Modular tool framework.
- Eight built-in tools.
- JARVIS Command Language.
- Local filesystem operations.

The next milestone is **v0.4.0 — Tool Ecosystem**, focused on improving the existing tools, stability, documentation, and testing. The Planner Engine is planned for **v0.5.0**.

---

## Roadmap

### Phase 1 — Foundation

**Status: Completed**

- Project structure
- Configuration system
- Rich terminal UI
- Logging
- Environment management

### Phase 2 — AI Core

**Status: Completed**

- Gemini provider
- Ollama provider
- Provider manager
- Automatic provider fallback

### Phase 3 — Memory

**Status: Completed**

- SQLite memory
- Memory repository
- Memory service
- Conversation manager

### Phase 4 — Tool Ecosystem

**Status: Core implementation completed; refinement ongoing**

- Tool framework
- Tool manager
- Tool catalog
- Calculator tool
- Time tool
- UUID tool
- Password generator
- Hash tool
- Clipboard tool
- System information tool
- File tool

**Current Focus**

- Tool documentation
- Stability improvements
- Comprehensive testing
- Browser tool

### Phase 5 — Planning Engine

**Status: Planned**

- Command parser
- Tool registry
- JCL routing
- Planner engine
- Multi-step task execution
- Tool chaining

### Phase 6 — Streaming

**Status: Planned**

- Token streaming
- Live response rendering
- Streaming providers
- Improved terminal experience

### Phase 7 — Voice

**Status: Planned**

- Speech-to-text
- Text-to-speech
- Wake-word detection
- Natural voice conversations

### Phase 8 — Vision

**Status: Planned**

- OCR
- Image understanding
- Screenshot analysis
- Camera support

### Phase 9 — Automation

**Status: Planned**

- Task scheduler
- Background jobs
- Reminder system
- Workflow automation

### Phase 10 — Multi-Agent System

**Status: Planned**

- Planner agent
- Coding agent
- Research agent
- Browser agent
- Task delegation

### Phase 11 — MCP Integration

**Status: Planned**

- GitHub
- Gmail
- Google Calendar
- Browser
- Databases
- External services

---

## Version Roadmap

| Version | Milestone |
|---|---|
| `v0.1` | Foundation |
| `v0.2` | AI Providers |
| `v0.3` | Tool Framework |
| `v0.4` | Tool Ecosystem |
| `v0.5` | Planning Engine |
| `v0.6` | Streaming |
| `v0.7` | Voice |
| `v0.8` | Vision |
| `v0.9` | Automation |
| `v1.0` | Stable Release |

---

## Tech Stack

| Area | Technology |
|---|---|
| Language | Python 3.12+ |
| Local AI | Ollama |
| Cloud AI | Google Gemini |
| Database | SQLite |
| Terminal UI | Rich, Prompt Toolkit |
| Configuration | Pydantic Settings, python-dotenv |
| Logging | Loguru |
| Dependency Management | uv |

---

## Contributing

JARVIS AI is currently a personal research and learning project. Active development is maintained by the author during the pre-release phase.

Suggestions, discussions, feature ideas, and bug reports are welcome through [GitHub Issues](https://github.com/rajveerrawachat/Jarvis-AI/issues).

If you'd like to contribute:

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Submit a Pull Request.

Please follow the existing project structure and coding style.

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

## Acknowledgements

Inspired by **J.A.R.V.I.S.** from the Marvel Cinematic Universe.

This project began in 2022 with **Health AI**, a rule-based assistant built using conditional logic. That first experiment sparked a lasting interest in building intelligent assistants.

JARVIS AI represents the next stage of that journey: understanding and implementing providers, memory, tools, commands, and architecture from first principles.

The long-term vision is to build a capable desktop AI assistant that can reason, remember, use tools, automate workflows, and assist with everyday computing through a modular and extensible architecture.

---

## Why JARVIS AI?

This project is an opportunity to explore and understand:

- AI system architecture
- LLM integration
- Tool use and orchestration
- Long-term memory
- Agent design
- Local AI
- Software engineering
- Intelligent automation

The emphasis is not only on creating an AI assistant, but also on learning how such systems are designed, built, tested, and evolved.

---

## Star the Repository

If you find this project interesting or would like to follow its progress, consider giving it a ⭐ on [GitHub](https://github.com/rajveerrawachat/Jarvis-AI).

> **"Inspired by J.A.R.V.I.S. Built to Learn. Engineered to Evolve."**
