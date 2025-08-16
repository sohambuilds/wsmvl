#!/usr/bin/env python3
"""
AGNO Workshop Quick Start Script
===============================

This script helps you quickly set up and test the AGNO workshop environment.
Run this first before starting the main workshop.

Usage:
    python quick_start.py
"""

import sys
import subprocess
import os
from pathlib import Path


def check_python_version():
    """Check if Python version is compatible"""
    min_version = (3, 12)
    current_version = sys.version_info[:2]
    
    if current_version < min_version:
        print(f"❌ Python {min_version[0]}.{min_version[1]}+ required. Current: {current_version[0]}.{current_version[1]}")
        return False
    
    print(f"✅ Python {current_version[0]}.{current_version[1]} - Compatible")
    return True


def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    try:
        # Install from pyproject.toml
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-e", "."
        ], capture_output=True, text=True, check=True)
        
        print("✅ Dependencies installed successfully")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        print("Trying alternative installation...")
        
        # Fallback: install individual packages
        packages = [
            "agno",
            "google-generativeai", 
            "yfinance",
            "python-dotenv",
            "requests",
            "beautifulsoup4"
        ]
        
        for package in packages:
            try:
                subprocess.run([
                    sys.executable, "-m", "pip", "install", package
                ], check=True, capture_output=True)
                print(f"✅ Installed {package}")
            except subprocess.CalledProcessError:
                print(f"❌ Failed to install {package}")
                return False
        
        return True


def create_env_file():
    """Create .env file if it doesn't exist"""
    env_file = Path(".env")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    print("📝 Creating .env template...")
    
    env_content = """# AGNO Workshop Environment Variables
# This workshop focuses on Gemini AI integration
# Get your Gemini API key from: https://aistudio.google.com/

# Required: Gemini API Key
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Web search API key for enhanced tools
SERPER_API_KEY=your_serper_key_here
"""
    
    try:
        with open(env_file, "w") as f:
            f.write(env_content)
        print("✅ Created .env template")
        print("⚠️  Please edit .env with your actual API keys!")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env: {e}")
        return False


def test_agno_import():
    """Test if AGNO can be imported"""
    print("\n🧪 Testing AGNO installation...")
    
    try:
        import agno
        print("✅ AGNO framework imported successfully")
        
        # Test basic agent creation
        agent = agno.Agent(
            name="TestBot",
            model="gemini-2.0-flash",
            instructions="You are a test bot"
        )
        print("✅ Basic agent creation works")
        return True
        
    except ImportError as e:
        print(f"❌ Failed to import AGNO: {e}")
        return False
    except Exception as e:
        print(f"❌ AGNO import error: {e}")
        return False


def check_api_key():
    """Check if Gemini API key is configured"""
    print("\n🔑 Checking API key configuration...")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        api_key = os.getenv("GEMINI_API_KEY")
        
        if not api_key:
            print("⚠️  GEMINI_API_KEY not found in environment")
            return False
        elif api_key == "your_gemini_api_key_here":
            print("⚠️  Please update GEMINI_API_KEY in .env file")
            return False
        else:
            print("✅ API key configured")
            return True
            
    except ImportError:
        print("❌ python-dotenv not installed")
        return False


def run_quick_test():
    """Run a quick test of the workshop setup"""
    print("\n🚀 Running quick test...")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        # Check API key
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key or api_key == "your_gemini_api_key_here":
            print("⚠️  Skipping live test - API key not configured")
            return True
        
        # Test basic agent interaction
        import agno
        
        test_agent = agno.Agent(
            name="QuickTestBot",
            model="gemini-2.0-flash",
            instructions="You are a test bot. Respond with exactly: 'Workshop setup successful!'"
        )
        
        response = test_agent.run("Test message")
        
        if response and response.content:
            print("✅ Live test successful!")
            print(f"Agent response: {response.content}")
            return True
        else:
            print("⚠️  Live test incomplete - check API key")
            return False
            
    except Exception as e:
        print(f"⚠️  Live test failed: {e}")
        print("This might be due to API key issues - check your configuration")
        return False


def print_next_steps():
    """Print next steps for the user"""
    print("\n🎯 Next Steps:")
    print("1. Edit .env file with your Gemini API key")
    print("   - Get your key from: https://aistudio.google.com/")
    print("2. Run the main workshop: python main.py")
    print("3. Or run advanced examples: python workshop_examples.py")
    print("4. Or run setup utilities: python workshop_utils.py")
    
    print("\n🔗 Useful Links:")
    print("- Google AI Studio: https://aistudio.google.com/")
    print("- AGNO Documentation: https://agno.readthedocs.io/")
    print("- Workshop README: README.md")


def main():
    """Main quick start function"""
    print("🚀 AGNO Workshop Quick Start")
    print("=" * 30)
    
    success_count = 0
    total_checks = 6
    
    # Run all setup checks
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", install_dependencies), 
        ("Environment File", create_env_file),
        ("AGNO Import", test_agno_import),
        ("API Key", check_api_key),
        ("Quick Test", run_quick_test)
    ]
    
    for check_name, check_func in checks:
        print(f"\n📋 {check_name}...")
        if check_func():
            success_count += 1
        
    # Summary
    print(f"\n📊 Setup Summary: {success_count}/{total_checks} checks passed")
    
    if success_count == total_checks:
        print("🎉 Workshop setup complete! Ready to start.")
    elif success_count >= 4:
        print("⚠️  Workshop mostly ready. Check warnings above.")
    else:
        print("❌ Setup incomplete. Please address the errors above.")
    
    print_next_steps()
    
    # Offer to launch main workshop
    if success_count >= 4:
        launch = input("\n🚀 Launch main workshop now? (y/n): ").lower().strip()
        if launch in ['y', 'yes']:
            try:
                import main
                main.main()
            except Exception as e:
                print(f"❌ Failed to launch workshop: {e}")
                print("Please run: python main.py")


if __name__ == "__main__":
    main()
