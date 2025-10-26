#!/usr/bin/env python3
"""
SkillFlow Automation Assistant - Main Entry Point
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def main():
    """Main entry point for the application"""
    print("SkillFlow Automation Assistant")
    print("=" * 40)
    
    # Check for required API keys
    openai_key = os.getenv("OPENAI_API_KEY")
    thesys_key = os.getenv("THESYS_API_KEY")
    
    if not openai_key:
        print("ERROR: OPENAI_API_KEY not configured in .env")
        sys.exit(1)
    
    if not thesys_key:
        print("ERROR: THESYS_API_KEY not configured in .env")
        sys.exit(1)
    
    print("✓ API keys configured")
    print("✓ Ready to start automation workflows")
    
    # TODO: Initialize core components
    # from pocketflow_core.pocketflow import PocketFlow
    # workflow = PocketFlow()

if __name__ == "__main__":
    main()

