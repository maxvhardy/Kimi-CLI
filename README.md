**KIMI CLI** – A stylish, context-aware command-line assistant powered by Groq’s `moonshotai/kimi-k2-instruct` model.

This Python terminal app combines chat and command execution in one elegant TUI. KIMI responds conversationally but can also run real Windows CMD commands when it outputs them wrapped in `{}`. Built with **Rich** for colorful panels and smooth interaction, it remembers your entire session context and executes live commands in real time.

**Features**

* 💬 Full chat interface with context memory
* ⚡ AI-controlled command execution (`{cmd}` syntax)
* 🪟 True CMD integration for Windows
* 🧠 Unlimited conversational recall

**Usage**

```bash
pip install groq rich
python kimi_cli_final.py
```

Ask questions, write code, or let KIMI run your system commands — all from one sleek terminal window.
