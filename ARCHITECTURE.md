# 🏗️ Architecture Documentation

## System Overview

The Hacking AI Assistant is a modular, locally-hosted AI chatbot system designed for cybersecurity assistance. It consists of three main components:

1. **AI Core** - Ollama/Llama3 integration and conversation management
2. **Discord Bot** - Discord.py-based interface for remote interaction
3. **Web Interface** - Flask-based dashboard for local interaction

## Component Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interfaces                          │
├──────────────────────┬──────────────────────────────────────┤
│   Discord Bot        │      Web Interface (Flask)           │
│   (discord_bot.py)   │      (web_interface.py)              │
└──────────────────────┴──────────────────────────────────────┘
            │                           │
            └───────────┬───────────────┘
                        ↓
        ┌───────────────────────────────────┐
        │       AI Core Layer               │
        ├───────────────┬───────────────────┤
        │  OllamaAI     │ Conversation      │
        │  (ai_core.py) │ Manager           │
        └───────────────┴───────────────────┘
                        ↓
        ┌───────────────────────────────────┐
        │    Command Execution Layer        │
        │    (command_executor.py)          │
        │  - Approval Mode                  │
        │  - YOLO Mode                      │
        │  - Safety Checks                  │
        └───────────────────────────────────┘
                        ↓
        ┌───────────────────────────────────┐
        │    System Command Execution       │
        │    (Windows subprocess)           │
        └───────────────────────────────────┘
```

## Module Details

### 1. AI Core (`src/ai_core.py`)

**Purpose:** Interface with Ollama for AI responses and manage conversation context.

**Classes:**
- `OllamaAI`: Handles communication with Ollama API
  - Methods: `generate()`, `check_connection()`
  - Manages: Model selection, temperature, context window

- `ConversationManager`: Manages per-user conversation history
  - Methods: `add_message()`, `get_history()`, `clear_history()`
  - Maintains: Rolling history buffer per user

**Key Features:**
- Async-ready architecture
- Automatic retry on connection errors
- Context window management
- Per-user conversation isolation

### 2. Command Executor (`src/command_executor.py`)

**Purpose:** Execute system commands with safety controls.

**Classes:**
- `CommandExecutor`: Manages command execution lifecycle
  - Modes: `ExecutionMode.APPROVAL`, `ExecutionMode.YOLO`
  - Methods: `execute_command()`, `set_mode()`, `add_pending_command()`

**Safety Features:**
1. **Command Sanitization:**
   - Blocks dangerous patterns (format, delete, shutdown)
   - Optional whitelist enforcement
   - Empty command detection

2. **Execution Controls:**
   - Timeout protection (configurable)
   - Return code tracking
   - Output capture (stdout + stderr)

3. **Logging:**
   - All executions logged to `logs/commands.log`
   - Timestamp, user, command, output recorded
   - Audit trail for security review

**Workflow:**

```
User Request → AI Suggests Command → Extract Command
                                           ↓
                                    Sanitize Check
                                           ↓
                                    ┌──────┴──────┐
                                    │             │
                                Approval       YOLO Mode
                                  Mode            │
                                    │             │
                                Pending ────→ Execute
                                Queue           Immediately
                                    ↓
                                User Decision
                                (Approve/Deny)
                                    ↓
                                 Execute
                                    ↓
                                Log Result
```

### 3. Discord Bot (`src/discord_bot.py`)

**Purpose:** Provide Discord-based interface to the AI assistant.

**Classes:**
- `HackingAIBot`: Discord bot with AI integration
  - Inherits: `discord.ext.commands.Bot`
  - Manages: Commands, message handling, async operations

**Commands:**
- `!yolo` - Toggle execution mode
- `!approve` - Approve pending command
- `!deny` - Deny pending command
- `!mode` - Check current mode
- `!clear` - Clear conversation history
- `!history` - View command history
- `!help` - Show help information

**Message Flow:**
```
Discord Message → on_message() → Process Commands?
                                        ↓ No
                                  Extract User Message
                                        ↓
                                  Get History
                                        ↓
                                  AI Generate
                                        ↓
                                  Extract Commands?
                                        ↓
                                  Handle Execution
                                  (Approval/YOLO)
                                        ↓
                                  Send Response
```

**Features:**
- DM and server channel support
- Mention-based activation
- Async message handling
- Long message splitting (2000 char limit)
- Embed formatting for commands/output
- Typing indicator during processing

### 4. Web Interface (`src/web_interface.py`)

**Purpose:** Provide local web-based chat interface.

**Framework:** Flask with CORS support

**Routes:**
- `GET /` - Main chat interface (HTML)
- `POST /api/chat` - Send message, get AI response
- `POST /api/execute` - Execute command
- `GET/POST /api/mode` - Get/set execution mode
- `GET /api/history` - Get conversation/command history
- `POST /api/clear` - Clear conversation
- `GET /api/status` - System status check

**Frontend Architecture:**

```
index.html (Template)
    ├── style.css (Styling)
    │   └── Glassmorphism design
    │       Gradient backgrounds
    │       Responsive layout
    │
    └── app.js (Logic)
        └── AIAssistant class
            ├── sendMessage()
            ├── executeCommand()
            ├── toggleMode()
            ├── updateStatus()
            └── loadHistory()
```

**UI Components:**
1. **Header:** Status indicator, mode toggle
2. **Chat Section:** Message display, input area
3. **Sidebar:** Command history, system info, help

**Real-time Features:**
- Auto-refresh status (30s intervals)
- Live command execution
- Dynamic UI updates
- Responsive design (mobile-friendly)

### 5. Utilities (`src/utils.py`)

**Purpose:** Shared helper functions and configuration management.

**Key Functions:**
- `load_config()` - Parse YAML configuration
- `load_system_prompt()` - Load AI system prompt
- `setup_logging()` - Configure logging system
- `extract_commands()` - Parse commands from AI response
- `sanitize_command()` - Validate command safety

**Logging System:**
- Console handler (colorful output)
- File handler (rotating logs)
- Configurable log levels
- Separate command execution log

## Data Flow

### Chat Request Flow

```
User Input (Discord/Web)
    ↓
[Interface Layer]
    ↓
Get Conversation History
    ↓
[AI Core - OllamaAI]
    ↓
Generate Response (Llama3)
    ↓
Extract Commands (if any)
    ↓
[Command Executor]
    ↓
Sanitize & Validate
    ↓
Mode Check (Approval/YOLO)
    ↓
Execute (if approved/YOLO)
    ↓
[Logging]
    ↓
Return to User
```

### Configuration Hierarchy

```
config.yaml (User configuration)
    ↓
Environment Variables (.env) [Future]
    ↓
Default Values (in code)
```

## Security Architecture

### Defense Layers

1. **Input Sanitization**
   - Command pattern matching
   - Dangerous keyword blocking
   - Empty input rejection

2. **Execution Controls**
   - Approval mode (default)
   - Whitelist enforcement
   - Timeout protection

3. **Isolation**
   - Per-user conversation isolation
   - Session-based web access
   - No cross-user data leakage

4. **Audit Trail**
   - All commands logged
   - Execution results recorded
   - Timestamp tracking

5. **Configuration Security**
   - Tokens in gitignored files
   - Local-only web interface (127.0.0.1)
   - No external API exposure

## Deployment Considerations

### Local Deployment (Current)
- Runs on localhost only
- No external network exposure
- Single-user or controlled multi-user

### Potential Enhancements
- Docker containerization
- Database for persistent history
- User authentication system
- Role-based access control
- Remote Ollama support
- Multi-model support

## Extension Points

### Adding New Commands (Discord)
```python
@self.command(name='newcmd', help='Description')
async def new_command(ctx):
    # Implementation
    await ctx.send(\"Response\")
```

### Adding New API Endpoints (Web)
```python
@self.app.route('/api/newroute', methods=['POST'])
def new_route():
    # Implementation
    return jsonify({'result': data})
```

### Custom Command Processors
```python
def custom_sanitizer(command: str) -> tuple:
    # Custom validation logic
    return (is_safe, reason)
```

### Alternative AI Backends
```python
class CustomAI:
    def generate(self, prompt, system_prompt, history):
        # Implement custom AI backend
        return response
```

## Performance Considerations

### Bottlenecks
1. Ollama response time (depends on model/hardware)
2. Subprocess execution (command timeout)
3. Discord rate limits (message sending)
4. Web interface concurrent requests

### Optimization Strategies
1. Async operations throughout
2. Conversation history trimming
3. Command output truncation
4. Response streaming (future)

## Testing Strategy

### Unit Tests (test_system.py)
- Module imports
- Configuration loading
- Conversation management
- Command executor modes
- File/directory structure

### Integration Tests (Manual)
- Discord bot connectivity
- Ollama communication
- Command execution
- Web interface functionality

### Security Tests
- Command sanitization
- Dangerous command blocking
- Timeout handling
- Error handling

## Monitoring and Debugging

### Log Files
- `logs/app.log` - General application logs
- `logs/commands.log` - Command execution audit

### Log Levels
- DEBUG: Detailed execution flow
- INFO: Normal operations
- WARNING: Potential issues
- ERROR: Failures and exceptions
- CRITICAL: System failures

### Debug Mode
Enable in config:
```yaml
web:
  debug: true
logging:
  level: \"DEBUG\"
```

## Future Architecture Plans

1. **Database Integration**
   - SQLite/PostgreSQL for persistent history
   - User management
   - Command templates

2. **Plugin System**
   - Custom command handlers
   - AI model adapters
   - Output formatters

3. **Advanced Security**
   - Sandboxed execution
   - Rate limiting
   - IP whitelisting

4. **Enhanced AI Features**
   - Multi-model support
   - Response streaming
   - Context memory optimization
   - Tool use capabilities

5. **Distributed Deployment**
   - Docker Compose setup
   - Kubernetes support
   - Load balancing
   - High availability

## Troubleshooting Architecture

### Common Issues and Solutions

1. **Ollama Connection Failed**
   - Check: Is Ollama service running?
   - Check: Is model downloaded?
   - Check: Port 11434 accessible?

2. **Discord Bot Not Responding**
   - Check: Token valid?
   - Check: Intents enabled?
   - Check: Bot has permissions?

3. **Command Execution Fails**
   - Check: Command in whitelist?
   - Check: Timeout sufficient?
   - Check: User permissions?

4. **Web Interface Errors**
   - Check: Port 5000 available?
   - Check: Flask dependencies installed?
   - Check: CORS configuration?

## Development Workflow

1. **Setup Development Environment**
   ```cmd
   python -m venv venv
   venv\\Scripts\\activate
   pip install -r requirements.txt
   ```

2. **Make Changes**
   - Edit source files in `src/`
   - Update tests in `test_system.py`
   - Update documentation

3. **Test Changes**
   ```cmd
   python test_system.py
   python run_web_interface.py  # Manual testing
   ```

4. **Deploy**
   - Commit changes
   - Update version in `src/__init__.py`
   - Update README if needed

## Conclusion

This architecture provides a solid foundation for a local AI assistant with:
- **Modularity:** Easy to extend and modify
- **Security:** Multiple layers of protection
- **Usability:** Multiple interfaces (Discord, Web)
- **Maintainability:** Clear separation of concerns
- **Scalability:** Can be enhanced for production use

The system is designed to be both powerful and safe, with emphasis on user control and transparency in all operations.
