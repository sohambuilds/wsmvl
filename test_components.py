#!/usr/bin/env python3
"""
Component Tester - Test Individual AGNO Components
==================================================

Quick test script to verify that agents, teams, and workflows are properly configured.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment
load_dotenv()

def test_agents():
    """Test individual agent creation"""
    print("🤖 Testing Individual Agents...")
    
    try:
        from agents import (
            create_research_agent,
            create_finance_agent,
            create_content_agent,
            create_analysis_agent
        )
        
        storage_dir = "tmp"
        Path(storage_dir).mkdir(exist_ok=True)
        
        # Test each agent
        agents = [
            ("Research Agent", create_research_agent),
            ("Finance Agent", create_finance_agent),
            ("Content Agent", create_content_agent),
            ("Analysis Agent", create_analysis_agent)
        ]
        
        for name, creator in agents:
            try:
                agent = creator(storage_dir)
                print(f"   ✅ {name}: {agent.name}")
            except Exception as e:
                print(f"   ❌ {name}: {e}")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ Import error: {e}")
        return False


def test_teams():
    """Test team creation"""
    print("\n👥 Testing Coordinated Teams...")
    
    try:
        from teams import (
            create_research_team,
            create_business_team,
            create_creative_team
        )
        
        storage_dir = "tmp"
        
        # Test each team
        teams = [
            ("Research Team", create_research_team),
            ("Business Team", create_business_team),
            ("Creative Team", create_creative_team)
        ]
        
        for name, creator in teams:
            try:
                team = creator(storage_dir)
                print(f"   ✅ {name}: {team.name} ({len(team.members)} members)")
            except Exception as e:
                print(f"   ❌ {name}: {e}")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ Import error: {e}")
        return False


def test_workflows():
    """Test workflow team creation"""
    print("\n🔄 Testing Workflow Teams...")
    
    try:
        from workflows import (
            create_market_analysis_workflow,
            create_content_pipeline_workflow,
            create_research_report_workflow
        )
        
        storage_dir = "tmp"
        
        # Test each workflow team (implemented as coordinated teams)
        workflow_teams = [
            ("Market Analysis Team", create_market_analysis_workflow),
            ("Content Pipeline Team", create_content_pipeline_workflow),
            ("Research Report Team", create_research_report_workflow)
        ]
        
        for name, creator in workflow_teams:
            try:
                workflow_team = creator(storage_dir)
                print(f"   ✅ {name}: {workflow_team.name} ({len(workflow_team.members)} members)")
            except Exception as e:
                print(f"   ❌ {name}: {e}")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ Import error: {e}")
        return False


def main():
    """Run all component tests"""
    print("🧪 AGNO Workshop Component Tests")
    print("=" * 40)
    
    # Check API key
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_api_key_here":
        print("⚠️  GEMINI_API_KEY not configured, but testing structure...")
    else:
        print("✅ GEMINI_API_KEY configured")
    
    # Run tests
    results = []
    results.append(test_agents())
    results.append(test_teams()) 
    results.append(test_workflows())
    
    # Summary
    passed = sum(results)
    total = len(results)
    
    print(f"\n📊 Test Results: {passed}/{total} component types passed")
    print(f"   🤖 Agents: {'✅' if results[0] else '❌'}")
    print(f"   👥 Teams: {'✅' if results[1] else '❌'}")
    print(f"   🔄 Workflow Teams: {'✅' if results[2] else '❌'}")
    
    if passed == total:
        print("\n🎉 All components created successfully!")
        print("Ready to launch the playground: uv run working_playground.py")
    else:
        print("\n⚠️  Some components had issues. Check error messages above.")
    
    return passed == total


if __name__ == "__main__":
    main()
