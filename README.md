# 🤖 Hacking AI Assistant

A comprehensive local AI chatbot system with Discord integration and web interface, specialized in cybersecurity and hacking assistance. Runs entirely on your local machine using Ollama and Llama3.

## ⚠️ Security Warning

**IMPORTANT: This tool can execute system commands on your machine!**

- Always review commands before execution (use Approval mode)
- YOLO mode executes commands without confirmation - use with extreme caution
- Keep your Discord bot token and configuration file secure
- This tool is intended for educational purposes and legitimate security research only
- The authors are not responsible for any misuse or damage caused by this software

## ✨ Features

### 🤖 Discord Bot Integration
- Chat with AI directly through Discord
- Conversation history and context awareness
- Commands: `!yolo`, `!approve`, `!deny`, `!mode`, `!clear`, `!history`, `!help`
- Support for both DMs and server channels (when mentioned)

### 🌐 Web Interface
- Modern, responsive chat dashboard
- Real-time conversation with AI
- System command execution logs
- Visual mode toggle (Approval/YOLO)
- Command history viewer
- System status monitoring

### ⚙️ System Command Execution
- **Approval Mode** (Default): Commands require user confirmation
- **YOLO Mode**: Commands execute automatically (⚠️ use with caution!)
- Command sanitization and safety checks
- Comprehensive execution logging
- Return code and output tracking

### 🛡️ Safety Features
- Configurable allowed commands list
- Dangerous command blocking (format, delete, shutdown, etc.)
- Command sanitization
- Execution timeout protection
- Detailed logging of all operations

## 📋 Requirements

- Windows 11 (designed for, but may work on Windows 10)
- Python 3.8 or higher
- 8GB+ RAM (16GB+ recommended)
- Internet connection (for Discord bot)
- Ollama with Llama3 model installed

## 🚀 Installation Guide

### Step 1: Install Python (if not already installed)

1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer and **check "Add Python to PATH"**
3. Verify installation:
   ```cmd
   python --version
   ```

### Step 2: Install Ollama and Llama3

If you don't have Ollama installed yet:

1. **Download Ollama:**
   - Visit [ollama.ai](https://ollama.ai)
   - Download the Windows installer
   - Run the installer

2. **Install Llama3 model:**
   ```cmd
   ollama pull llama3
   ```

3. **Verify Ollama is running:**
   ```cmd
   ollama list
   ```
   You should see `llama3` in the list.

4. **Start Ollama service (if not running):**
   ```cmd
   ollama serve
   ```
   Keep this terminal open, or Ollama will run as a background service.

### Step 3: Create Discord Bot

1. **Go to Discord Developer Portal:**
   - Visit [discord.com/developers/applications](https://discord.com/developers/applications)
   - Log in with your Discord account

2. **Create New Application:**
   - Click "New Application"
   - Give it a name (e.g., "Hacking AI Assistant")
   - Click "Create"

3. **Create Bot:**
   - Go to the "Bot" tab in the left sidebar
   - Click "Add Bot" → "Yes, do it!"
   - Under "Privileged Gateway Intents", enable:
     - ✅ MESSAGE CONTENT INTENT
     - ✅ SERVER MEMBERS INTENT (optional)
     - ✅ PRESENCE INTENT (optional)
   - Click "Save Changes"

4. **Get Bot Token:**
   - Under "TOKEN" section, click "Reset Token"
   - Click "Copy" to copy your bot token
   - **⚠️ IMPORTANT:** Save this token securely - you'll need it for configuration
   - **Never share this token publicly!**

5. **Invite Bot to Your Server:**
   - Go to "OAuth2" → "URL Generator" in the left sidebar
   - Under "SCOPES", check:
     - ✅ bot
   - Under "BOT PERMISSIONS", check:
     - ✅ Read Messages/View Channels
     - ✅ Send Messages
     - ✅ Send Messages in Threads
     - ✅ Embed Links
     - ✅ Attach Files
     - ✅ Read Message History
     - ✅ Add Reactions
   - Copy the generated URL at the bottom
   - Paste it in your browser and select your server
   - Click "Authorize"

### Step 4: Install Hacking AI Assistant

1. **Download/Clone the project:**
   ```cmd
   cd C:\Users\YourUsername\Documents
   git clone <repository-url>
   cd hacking_ai_assistant
   ```
   
   Or if you have the files already, navigate to the project directory.

2. **Create virtual environment (recommended):**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```cmd
   pip install -r requirements.txt
   ```

### Step 5: Configure the Application

1. **Copy example configuration:**
   ```cmd
   copy config\config.yaml.example config\config.yaml
   ```

2. **Edit configuration:**
   - Open `config\config.yaml` in a text editor (Notepad++, VS Code, etc.)
   - Replace `YOUR_DISCORD_BOT_TOKEN_HERE` with your actual Discord bot token
   - Adjust other settings as needed:
     ```yaml
     discord:
       token: "YOUR_ACTUAL_BOT_TOKEN_HERE"
       command_prefix: "!"
     
     ollama:
       base_url: "http://localhost:11434"
       model: "llama3"
       temperature: 0.7
     
     commands:
       default_mode: "approval"  # "approval" or "yolo"
     ```

3. **Customize system prompt (optional):**
   - Edit `config\system_prompt.txt` to customize the AI's behavior
   - Default is focused on cybersecurity/hacking assistance

## 🎮 Usage

### Running the Discord Bot

1. **Activate virtual environment (if using):**
   ```cmd
   venv\Scripts\activate
   ```

2. **Start the bot:**
   ```cmd
   python run_discord_bot.py
   ```

3. **Use the bot:**
   - Send a DM to the bot, or mention it in a server: `@YourBot hello`
   - Available commands:
     - `!yolo` - Toggle YOLO mode (auto-execute commands)
     - `!approve` - Approve pending command
     - `!deny` - Deny pending command
     - `!mode` - Check current execution mode
     - `!clear` - Clear conversation history
     - `!history [limit]` - Show recent command history
     - `!help` - Show help message

### Running the Web Interface

1. **Activate virtual environment (if using):**
   ```cmd
   venv\Scripts\activate
   ```

2. **Start the web server:**
   ```cmd
   python run_web_interface.py
   ```

3. **Access the interface:**
   - Open your browser and go to: `http://localhost:5000`
   - Start chatting with the AI!

### Running Both Simultaneously

You can run both the Discord bot and web interface at the same time:

**Terminal 1:**
```cmd
venv\Scripts\activate
python run_discord_bot.py
```

**Terminal 2:**
```cmd
venv\Scripts\activate
python run_web_interface.py
```

## 🔧 Configuration Options

### Discord Settings
```yaml
discord:
  token: "your_token"        # Your Discord bot token
  command_prefix: "!"         # Command prefix for bot commands
```

### Ollama Settings
```yaml
ollama:
  base_url: "http://localhost:11434"  # Ollama server URL
  model: "llama3"                      # Model to use (llama3, llama2, etc.)
  temperature: 0.7                     # Response randomness (0.0-1.0)
```

### Web Interface Settings
```yaml
web:
  host: "127.0.0.1"    # Listen address (127.0.0.1 for local only)
  port: 5000           # Port to run on
  debug: false         # Debug mode (set to true for development)
```

### Command Execution Settings
```yaml
commands:
  default_mode: "approval"     # "approval" or "yolo"
  timeout: 60                  # Command execution timeout (seconds)
  allowed_commands:            # Whitelist of allowed commands (optional)
    - "dir"
    - "ipconfig"
    - "netstat"
    - "ping"
    # Add more as needed
```

### Logging Settings
```yaml
logging:
  level: "INFO"              # DEBUG, INFO, WARNING, ERROR, CRITICAL
  max_file_size: 10485760    # 10 MB
  backup_count: 5            # Number of backup log files to keep
```

## 📁 Project Structure

```
hacking_ai_assistant/
├── config/
│   ├── config.yaml.example      # Example configuration
│   ├── config.yaml              # Your actual config (gitignored)
│   └── system_prompt.txt        # AI system prompt
├── src/
│   ├── __init__.py
│   ├── ai_core.py               # Ollama integration
│   ├── discord_bot.py           # Discord bot logic
│   ├── web_interface.py         # Flask web app
│   ├── command_executor.py      # Command execution
│   └── utils.py                 # Helper functions
├── web/
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css        # Web UI styles
│   │   └── js/
│   │       └── app.js           # Web UI JavaScript
│   └── templates/
│       └── index.html           # Web UI template
├── logs/                        # Log files (auto-created)
│   ├── app.log                  # Application logs
│   └── commands.log             # Command execution logs
├── requirements.txt             # Python dependencies
├── run_discord_bot.py           # Discord bot entry point
├── run_web_interface.py         # Web interface entry point
└── README.md                    # This file
```

## 🐛 Troubleshooting

### Ollama Connection Issues

**Problem:** "Failed to connect to Ollama"

**Solutions:**
1. Ensure Ollama is running:
   ```cmd
   ollama serve
   ```
2. Check if Llama3 is installed:
   ```cmd
   ollama list
   ```
3. Verify Ollama URL in `config.yaml` (default: `http://localhost:11434`)

### Discord Bot Not Responding

**Problem:** Bot is online but doesn't respond

**Solutions:**
1. Verify MESSAGE CONTENT INTENT is enabled in Discord Developer Portal
2. Check bot has proper permissions in the server
3. Ensure you're mentioning the bot or DMing it (unless in DM channel)
4. Check logs in `logs/app.log` for errors

### Import Errors

**Problem:** "ModuleNotFoundError: No module named 'discord'" or similar

**Solutions:**
1. Ensure virtual environment is activated:
   ```cmd
   venv\Scripts\activate
   ```
2. Reinstall dependencies:
   ```cmd
   pip install -r requirements.txt
   ```

### Command Execution Fails

**Problem:** Commands won't execute or fail with permission errors

**Solutions:**
1. Run the application as Administrator (right-click → "Run as administrator")
2. Check if command is in the allowed list (if configured)
3. Review `logs/commands.log` for detailed error messages
4. Some commands may require specific tools or permissions

### Web Interface Connection Refused

**Problem:** Cannot access web interface at localhost:5000

**Solutions:**
1. Check if the port is already in use:
   ```cmd
   netstat -ano | findstr :5000
   ```
2. Change port in `config.yaml` if needed
3. Ensure no firewall is blocking the connection
4. Try accessing `http://127.0.0.1:5000` instead

## 🔒 Security Best Practices

1. **Keep your config private:**
   - Never commit `config/config.yaml` to version control
   - Never share your Discord bot token

2. **Use Approval Mode by default:**
   - Only use YOLO mode in controlled environments
   - Review all commands before execution

3. **Limit allowed commands:**
   - Configure the `allowed_commands` list in `config.yaml`
   - Only allow commands you trust and need

4. **Review logs regularly:**
   - Check `logs/commands.log` for executed commands
   - Monitor `logs/app.log` for suspicious activity

5. **Keep dependencies updated:**
   ```cmd
   pip install --upgrade -r requirements.txt
   ```

6. **Run in a controlled environment:**
   - Consider using a VM for testing
   - Don't expose the web interface to the internet without proper security

## 🎯 Use Cases

- **Learning cybersecurity:** Ask about security concepts, tools, and techniques
- **System administration:** Get help with Windows commands and scripts
- **Network analysis:** Analyze network configurations and troubleshoot issues
- **Automation:** Generate and execute command sequences for repetitive tasks
- **Security research:** Test and document security procedures
- **Documentation:** Generate documentation for security processes

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is provided as-is for educational purposes. Use responsibly and ethically.

## ⚖️ Legal Disclaimer

This tool is intended for:
- Educational purposes
- Legitimate security research
- Authorized penetration testing
- Personal system administration

**Users are solely responsible for their actions.** Unauthorized access to systems, networks, or data is illegal. Always obtain proper authorization before testing or accessing systems you don't own.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai) for local LLM hosting
- [Meta](https://ai.meta.com/llama/) for the Llama3 model
- [Discord.py](https://discordpy.readthedocs.io/) for Discord integration
- [Flask](https://flask.palletsprojects.com/) for the web framework

## 📞 Support

If you encounter issues:
1. Check the Troubleshooting section above
2. Review logs in the `logs/` directory
3. Ensure all dependencies are installed correctly
4. Verify Ollama and the model are working independently

---

**Made with ❤️ for cybersecurity enthusiasts and ethical hackers**

*Remember: With great power comes great responsibility. Use this tool wisely and ethically.*
