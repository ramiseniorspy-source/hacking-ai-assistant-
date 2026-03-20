# 🚀 Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites

- ✅ Windows 11
- ✅ Python 3.8+ installed
- ✅ Ollama installed with Llama3 model
- ✅ Discord bot token (see main README for details)

## Quick Setup

### 1. Install Dependencies (30 seconds)

```cmd
pip install -r requirements.txt
```

### 2. Configure (2 minutes)

```cmd
# Copy example config
copy config\config.yaml.example config\config.yaml

# Edit config.yaml and add your Discord bot token
notepad config\config.yaml
```

Replace `YOUR_DISCORD_BOT_TOKEN_HERE` with your actual token.

### 3. Start Ollama (if not running)

```cmd
ollama serve
```

### 4. Run the Application

**Option A: Discord Bot**
```cmd
python run_discord_bot.py
```

**Option B: Web Interface**
```cmd
python run_web_interface.py
```
Then open: http://localhost:5000

**Option C: Both (use two terminals)**
```cmd
# Terminal 1
python run_discord_bot.py

# Terminal 2
python run_web_interface.py
```

## First Commands

### In Discord:
- Mention your bot: `@YourBot how do I check my IP address?`
- Use commands: `!help`, `!mode`, `!yolo`

### In Web Interface:
- Just type in the chat box!
- Toggle modes with the header button
- Watch command execution in real-time

## Tips

- 🔒 **Start in Approval mode** for safety
- 📝 Check `logs/` folder for detailed logs
- 🛡️ Review commands before approving
- ⚡ Only use YOLO mode when you trust the commands

## Troubleshooting

**Bot not responding?**
- Check Discord bot token in config.yaml
- Enable MESSAGE CONTENT INTENT in Discord Developer Portal
- Mention the bot in server or DM it

**Ollama connection error?**
- Run `ollama serve` in a terminal
- Verify Llama3 is installed: `ollama list`

**Module not found?**
- Install requirements: `pip install -r requirements.txt`
- Consider using a virtual environment

## Next Steps

1. Customize `config/system_prompt.txt` for your needs
2. Add your preferred commands to `allowed_commands` in config
3. Explore the web interface at http://localhost:5000
4. Check out the full README.md for advanced features

---

**Ready to hack (ethically)! 🎯**
