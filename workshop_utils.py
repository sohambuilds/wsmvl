"""
Workshop Utilities - Helper Functions for AGNO Workshop
======================================================

This module contains utility functions to support the AGNO workshop,
including setup helpers, validation functions, and common patterns.
"""

import os
import sys
from typing import Optional, Dict, Any
from dotenv import load_dotenv


def validate_environment() -> Dict[str, bool]:
    """
    Validate that all required environment variables and dependencies are available.
    
    Returns:
        Dictionary with validation results
    """
    results = {
        'env_loaded': False,
        'gemini_key': False,
        'agno_installed': False,
        'optional_keys': {}
    }
    
    # Load environment
    try:
        load_dotenv()
        results['env_loaded'] = True
    except Exception:
        results['env_loaded'] = False
    
    # Check Gemini API key
    gemini_key = os.getenv("GEMINI_API_KEY")
    results['gemini_key'] = bool(gemini_key and gemini_key != "your_gemini_api_key_here")
    
    # Check AGNO installation
    try:
        import agno
        results['agno_installed'] = True
    except ImportError:
        results['agno_installed'] = False
    
    # Check optional API keys (web search only)
    optional_keys = [
        'SERPER_API_KEY',
        'GOOGLE_SEARCH_API_KEY'
    ]
    
    for key in optional_keys:
        value = os.getenv(key)
        results['optional_keys'][key] = bool(value and value != f"your_{key.lower()}_here")
    
    return results


def print_validation_report(results: Dict[str, bool]) -> bool:
    """
    Print a formatted validation report.
    
    Args:
        results: Validation results from validate_environment()
        
    Returns:
        True if all required components are valid, False otherwise
    """
    print("\n🔍 Environment Validation Report")
    print("=" * 40)
    
    # Required components
    print("📋 Required Components:")
    status = "✅" if results['env_loaded'] else "❌"
    print(f"   {status} Environment file (.env) loaded")
    
    status = "✅" if results['gemini_key'] else "❌"
    print(f"   {status} Gemini API Key configured")
    
    status = "✅" if results['agno_installed'] else "❌"
    print(f"   {status} AGNO framework installed")
    
    # Optional components
    print("\n🔧 Optional Components:")
    for key, valid in results['optional_keys'].items():
        status = "✅" if valid else "⚪"
        display_name = key.replace('_', ' ').title()
        print(f"   {status} {display_name}")
    
    # Overall status
    required_valid = all([
        results['env_loaded'],
        results['gemini_key'], 
        results['agno_installed']
    ])
    
    print(f"\n🎯 Overall Status: {'✅ Ready for workshop!' if required_valid else '❌ Setup required'}")
    
    if not required_valid:
        print("\n💡 Setup Instructions:")
        if not results['agno_installed']:
            print("   - Install AGNO: pip install agno")
        if not results['gemini_key']:
            print("   - Set GEMINI_API_KEY in .env file")
            print("   - Get your key from: https://aistudio.google.com/")
    
    return required_valid


def setup_workshop_environment() -> bool:
    """
    Complete workshop environment setup with validation.
    
    Returns:
        True if setup successful, False otherwise
    """
    print("🚀 Setting up AGNO Workshop Environment...")
    
    # Validate environment
    results = validate_environment()
    success = print_validation_report(results)
    
    if success:
        print("\n✨ Workshop environment ready!")
        print("You can now run the workshop examples.")
    else:
        print("\n⚠️  Please complete the setup steps above before continuing.")
    
    return success


def get_available_models() -> Dict[str, list]:
    """
    Get list of available Gemini models for this workshop.
    
    Returns:
        Dictionary mapping providers to available models
    """
    models = {
        'gemini': [
            'gemini-2.0-flash',  # Fast and efficient - recommended for most tasks
            'gemini-2.0-pro',   # More capable but slower
            'gemini-1.0-pro'    # Legacy model
        ]
    }
    
    return models


def print_available_tools():
    """Print information about available AGNO tools."""
    print("\n🛠️  Available AGNO Tools")
    print("=" * 30)
    
    tools_info = {
        'ReasoningTools': {
            'description': 'Mathematical calculations and logical reasoning',
            'use_cases': ['Complex math problems', 'Statistical analysis', 'Logic puzzles'],
            'required_keys': []
        },
        'YFinanceTools': {
            'description': 'Financial data and stock market analysis',
            'use_cases': ['Stock prices', 'Market data', 'Financial metrics'],
            'required_keys': []
        },
        'WebTools': {
            'description': 'Web search and information gathering',
            'use_cases': ['Research', 'Current events', 'General information'],
            'required_keys': ['SERPER_API_KEY (optional)']
        },
        'MCPTools': {
            'description': 'Model Context Protocol integration',
            'use_cases': ['System integration', 'File operations', 'Advanced workflows'],
            'required_keys': ['Varies by MCP server']
        }
    }
    
    for tool_name, info in tools_info.items():
        print(f"\n📦 {tool_name}")
        print(f"   Description: {info['description']}")
        print(f"   Use Cases: {', '.join(info['use_cases'])}")
        if info['required_keys']:
            print(f"   Required Keys: {', '.join(info['required_keys'])}")
        else:
            print("   Required Keys: None")


def create_env_template():
    """Create a template .env file if it doesn't exist."""
    env_path = ".env"
    env_template_content = """# AGNO Workshop Environment Variables
# This workshop focuses on Gemini AI integration

# Required: Gemini API Key from Google AI Studio
# Get your key from: https://aistudio.google.com/
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Web search API keys (for enhanced web tools)
SERPER_API_KEY=your_serper_key_here
GOOGLE_SEARCH_API_KEY=your_google_search_key_here
GOOGLE_SEARCH_CSE_ID=your_google_search_cse_id_here

# Optional: Other tool configurations as needed
"""
    
    if not os.path.exists(env_path):
        try:
            with open(env_path, 'w') as f:
                f.write(env_template_content)
            print(f"✅ Created {env_path} template file")
            print("Please edit it with your actual API keys")
            return True
        except Exception as e:
            print(f"❌ Failed to create {env_path}: {str(e)}")
            return False
    else:
        print(f"📁 {env_path} already exists")
        return True


def interactive_setup():
    """Interactive setup wizard for the workshop."""
    print("\n🎯 AGNO Workshop Setup Wizard")
    print("=" * 35)
    
    # Check if .env exists
    env_exists = os.path.exists(".env")
    if not env_exists:
        create_env = input("Create .env template file? (y/n): ").lower().strip()
        if create_env in ['y', 'yes']:
            create_env_template()
    
    # Validate current setup
    print("\n🔍 Checking current setup...")
    results = validate_environment()
    print_validation_report(results)
    
    # Offer to install dependencies
    if not results['agno_installed']:
        install_agno = input("\nInstall AGNO framework? (y/n): ").lower().strip()
        if install_agno in ['y', 'yes']:
            print("Run: pip install agno")
    
    # Show available tools
    show_tools = input("\nShow available tools information? (y/n): ").lower().strip()
    if show_tools in ['y', 'yes']:
        print_available_tools()
    
    print("\n✨ Setup wizard complete!")
    print("Please ensure your API keys are configured in .env before running the workshop.")


if __name__ == "__main__":
    """Run setup utilities directly."""
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "validate":
            results = validate_environment()
            print_validation_report(results)
        elif command == "setup":
            setup_workshop_environment()
        elif command == "interactive":
            interactive_setup()
        elif command == "tools":
            print_available_tools()
        elif command == "env":
            create_env_template()
        else:
            print("Available commands: validate, setup, interactive, tools, env")
    else:
        interactive_setup()
