#!/usr/bin/env python3
"""Main entry point for web interface"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.utils import load_config, setup_logging
from src.web_interface import create_web_interface


def main():
    """Main function"""
    print("="*60)
    print("🤖 Hacking AI Assistant - Web Interface")
    print("="*60)
    print()
    
    try:
        # Load configuration
        print("Loading configuration...")
        config = load_config()
        print("✅ Configuration loaded")
        
        # Setup logging
        logger = setup_logging(config)
        logger.info("Starting web interface")
        print("✅ Logging initialized")
        print()
        
        # Create and run web interface
        web_interface = create_web_interface(config)
        web_interface.run()
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease ensure config/config.yaml exists.")
        print("You can copy config/config.yaml.example to config/config.yaml")
        print("and update it with your settings.\n")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⏹️  Web interface stopped by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
