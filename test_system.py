#!/usr/bin/env python3
"""Basic system test for Hacking AI Assistant"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.utils import load_config, load_system_prompt
from src.ai_core import OllamaAI, ConversationManager
from src.command_executor import CommandExecutor


def test_imports():
    """Test if all modules can be imported"""
    print("\n[TEST] Checking imports...")
    try:
        from src import utils, ai_core, command_executor, discord_bot, web_interface
        print("✅ All modules imported successfully")
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False


def test_config():
    """Test configuration loading"""
    print("\n[TEST] Checking configuration...")
    try:
        # Check if example config exists
        example_path = os.path.join(os.path.dirname(__file__), 'config', 'config.yaml.example')
        if not os.path.exists(example_path):
            print("❌ Example config not found")
            return False
        print("✅ Example config exists")
        
        # Check if actual config exists
        config_path = os.path.join(os.path.dirname(__file__), 'config', 'config.yaml')
        if os.path.exists(config_path):
            print("✅ Config file exists")
            try:
                config = load_config(config_path)
                print("✅ Config loaded successfully")
                return True
            except Exception as e:
                print(f"❌ Config loading failed: {e}")
                return False
        else:
            print("⚠️  Config file not created yet (copy from example)")
            return True  # Not a failure, just not set up yet
            
    except Exception as e:
        print(f"❌ Config test failed: {e}")
        return False


def test_system_prompt():
    """Test system prompt loading"""
    print("\n[TEST] Checking system prompt...")
    try:
        prompt = load_system_prompt()
        if prompt and len(prompt) > 0:
            print(f"✅ System prompt loaded ({len(prompt)} chars)")
            return True
        else:
            print("❌ System prompt is empty")
            return False
    except Exception as e:
        print(f"❌ System prompt test failed: {e}")
        return False


def test_conversation_manager():
    """Test conversation manager"""
    print("\n[TEST] Checking conversation manager...")
    try:
        cm = ConversationManager(max_history=5)
        cm.add_message("test_user", "user", "Hello")
        cm.add_message("test_user", "assistant", "Hi there!")
        history = cm.get_history("test_user")
        if len(history) == 2:
            print("✅ Conversation manager works correctly")
            cm.clear_history("test_user")
            return True
        else:
            print(f"❌ Conversation manager returned wrong history length: {len(history)}")
            return False
    except Exception as e:
        print(f"❌ Conversation manager test failed: {e}")
        return False


def test_command_executor():
    """Test command executor initialization"""
    print("\n[TEST] Checking command executor...")
    try:
        config = {
            'commands': {
                'default_mode': 'approval',
                'timeout': 60
            },
            'logging': {
                'level': 'INFO'
            }
        }
        executor = CommandExecutor(config, 'approval')
        
        # Test mode switching
        executor.set_mode('yolo')
        if executor.get_mode() == 'yolo':
            print("✅ Command executor mode switching works")
            executor.set_mode('approval')
            return True
        else:
            print("❌ Mode switching failed")
            return False
            
    except Exception as e:
        print(f"❌ Command executor test failed: {e}")
        return False


def test_directory_structure():
    """Test if all required directories exist"""
    print("\n[TEST] Checking directory structure...")
    base_dir = os.path.dirname(__file__)
    required_dirs = [
        'config',
        'src',
        'web',
        'web/static',
        'web/static/css',
        'web/static/js',
        'web/templates',
        'logs'
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        full_path = os.path.join(base_dir, dir_path)
        if os.path.exists(full_path):
            print(f"✅ {dir_path}/")
        else:
            print(f"❌ {dir_path}/ - MISSING")
            all_exist = False
    
    return all_exist


def test_required_files():
    """Test if all required files exist"""
    print("\n[TEST] Checking required files...")
    base_dir = os.path.dirname(__file__)
    required_files = [
        'requirements.txt',
        'README.md',
        'run_discord_bot.py',
        'run_web_interface.py',
        'config/config.yaml.example',
        'config/system_prompt.txt',
        'src/__init__.py',
        'src/utils.py',
        'src/ai_core.py',
        'src/command_executor.py',
        'src/discord_bot.py',
        'src/web_interface.py',
        'web/templates/index.html',
        'web/static/css/style.css',
        'web/static/js/app.js'
    ]
    
    all_exist = True
    for file_path in required_files:
        full_path = os.path.join(base_dir, file_path)
        if os.path.exists(full_path):
            size = os.path.getsize(full_path)
            print(f"✅ {file_path} ({size} bytes)")
        else:
            print(f"❌ {file_path} - MISSING")
            all_exist = False
    
    return all_exist


def main():
    """Run all tests"""
    print("="*60)
    print("🧨 Hacking AI Assistant - System Test")
    print("="*60)
    
    tests = [
        ("Imports", test_imports),
        ("Directory Structure", test_directory_structure),
        ("Required Files", test_required_files),
        ("Configuration", test_config),
        ("System Prompt", test_system_prompt),
        ("Conversation Manager", test_conversation_manager),
        ("Command Executor", test_command_executor),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("📊 Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print("\n" + "="*60)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ All tests passed! System is ready to use.")
        print("\nNext steps:")
        print("1. Copy config/config.yaml.example to config/config.yaml")
        print("2. Add your Discord bot token to config.yaml")
        print("3. Ensure Ollama is running: ollama serve")
        print("4. Run: python run_discord_bot.py or python run_web_interface.py")
    else:
        print(f"⚠️  {total - passed} test(s) failed. Please review the errors above.")
    
    print("="*60 + "\n")
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
