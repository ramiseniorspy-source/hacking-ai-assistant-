#!/usr/bin/env python3
"""Main entry point for Discord bot"""
import asyncio
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.utils import load_config, setup_logging
from src.discord_bot import run_discord_bot


def main():
    """Main function"""
    print("="*60)
    print("🤖 Hacking AI Assistant - Discord Bot")
    print("="*60)
    print()
    
    try:
        # Load configuration
        print("Loading configuration...")
        config = load_config()
        print("✅ Configuration loaded")
        
        # Setup logging
        logger = setup_logging(config)
        logger.info("Starting Discord bot")
        print("✅ Logging initialized")
        print()
        
        # Run bot
        print("Starting Discord bot...")
        print("Press Ctrl+C to stop")
        print()
        
        asyncio.run(run_discord_bot(config))
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease ensure config/config.yaml exists.")
        print("You can copy config/config.yaml.example to config/config.yaml")
        print("and update it with your settings.\n")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⏹️  Bot stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
