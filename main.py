"""
AGNO Framework Workshop - Multi-Agent System with Gemini
========================================================

This workshop demonstrates:
1. Basic AGNO agent setup with Gemini
2. Using ReasoningTools for mathematical operations
3. Integrating YFinanceTools for financial data
4. Multi-agent coordination examples
5. MCPTools integration (if available)
"""

import os
import sys
from dotenv import load_dotenv
from agno import Agent
from agno.tools import ReasoningTools, YFinanceTools, WebTools
from workshop_utils import setup_workshop_environment, print_available_tools


def setup_environment():
    """Setup environment variables for API keys"""
    load_dotenv()
    
    # Check for required API keys
    gemini_key = os.getenv("GEMINI_API_KEY")
    if not gemini_key:
        print("⚠️  Warning: GEMINI_API_KEY not found in environment")
        print("Please set your Gemini API key in a .env file")
        return False
    return True


def example_1_basic_agent():
    """Example 1: Basic AGNO agent with Gemini"""
    print("\n🤖 Example 1: Basic AGNO Agent with Gemini")
    print("=" * 50)
    
    # Create a basic agent with Gemini
    agent = Agent(
        name="WorkshopBot",
        model="gemini-2.0-flash",
        instructions="You are a helpful AI assistant in a workshop setting. Be concise and educational.",
        show_tool_calls=True,
        markdown=True
    )
    
    # Simple conversation
    response = agent.run("Explain what AGNO framework is in 2 sentences.")
    print(f"Agent Response: {response.content}")
    
    return agent


def example_2_reasoning_tools():
    """Example 2: Agent with ReasoningTools for mathematical operations"""
    print("\n🧮 Example 2: Agent with ReasoningTools")
    print("=" * 50)
    
    # Create agent with reasoning capabilities
    math_agent = Agent(
        name="MathBot",
        model="gemini-2.0-flash", 
        instructions="""You are a mathematical reasoning assistant. 
        Use the reasoning tools to solve complex mathematical problems step by step.
        Always explain your reasoning process.""",
        tools=[ReasoningTools()],
        show_tool_calls=True,
        markdown=True
    )
    
    # Mathematical problem
    problem = """
    A company's stock price increased by 15% in Q1, decreased by 8% in Q2, 
    increased by 22% in Q3, and decreased by 5% in Q4. 
    If the initial stock price was $100, what is the final price?
    """
    
    response = math_agent.run(problem)
    print(f"Math Agent Response: {response.content}")
    
    return math_agent


def example_3_financial_agent():
    """Example 3: Agent with YFinanceTools for financial data"""
    print("\n📊 Example 3: Financial Agent with YFinanceTools")
    print("=" * 50)
    
    # Create financial analyst agent
    finance_agent = Agent(
        name="FinanceAnalyst",
        model="gemini-2.0-flash",
        instructions="""You are a financial analyst. Use YFinance tools to get real stock data 
        and provide insightful analysis. Always cite the data source and timestamp.""",
        tools=[YFinanceTools()],
        show_tool_calls=True,
        markdown=True
    )
    
    # Financial query
    query = "Get the current stock price and basic info for Apple (AAPL) and provide a brief analysis."
    
    response = finance_agent.run(query)
    print(f"Finance Agent Response: {response.content}")
    
    return finance_agent


def example_4_multi_tool_agent():
    """Example 4: Agent with multiple tools (Reasoning + Finance + Web)"""
    print("\n🛠️  Example 4: Multi-Tool Agent")
    print("=" * 50)
    
    # Create agent with multiple tools
    multi_agent = Agent(
        name="SuperAnalyst",
        model="gemini-2.0-flash",
        instructions="""You are a comprehensive analyst with access to reasoning, 
        financial data, and web search capabilities. Use multiple tools when needed 
        to provide thorough analysis.""",
        tools=[ReasoningTools(), YFinanceTools(), WebTools()],
        show_tool_calls=True,
        markdown=True
    )
    
    # Complex query requiring multiple tools
    query = """
    Research Tesla's recent stock performance and calculate the percentage change 
    from its 52-week high. Also search for any recent news about Tesla that might 
    explain the performance.
    """
    
    response = multi_agent.run(query)
    print(f"Multi-Tool Agent Response: {response.content}")
    
    return multi_agent


def example_5_agent_levels():
    """Example 5: Different agent capability levels"""
    print("\n🎚️  Example 5: Agent Capability Levels")
    print("=" * 50)
    
    # Level 1 Agent - Basic
    level1_agent = Agent(
        name="BasicAssistant",
        model="gemini-2.0-flash",
        instructions="You are a basic assistant. Answer questions directly.",
    )
    
    # Level 3 Agent - Enhanced with tools
    level3_agent = Agent(
        name="EnhancedAssistant", 
        model="gemini-2.0-flash",
        instructions="You are an enhanced assistant with reasoning and analysis tools.",
        tools=[ReasoningTools()],
        show_tool_calls=True
    )
    
    question = "What is 15% of 847 plus 23% of 1,250?"
    
    print("Level 1 Agent (No tools):")
    response1 = level1_agent.run(question)
    print(f"Response: {response1.content}\n")
    
    print("Level 3 Agent (With ReasoningTools):")
    response3 = level3_agent.run(question)
    print(f"Response: {response3.content}")
    
    return level1_agent, level3_agent


def example_6_mcp_tools():
    """Example 6: MCPTools integration (if available)"""
    print("\n🔧 Example 6: MCPTools Integration")
    print("=" * 50)
    
    try:
        from agno.tools import MCPTools
        
        # Create agent with MCP tools
        mcp_agent = Agent(
            name="MCPBot",
            model="gemini-2.0-flash",
            instructions="You are an assistant with MCP (Model Context Protocol) tools.",
            tools=[MCPTools()],
            show_tool_calls=True,
            markdown=True
        )
        
        query = "Use MCP tools to help with system information or file operations."
        response = mcp_agent.run(query)
        print(f"MCP Agent Response: {response.content}")
        
        return mcp_agent
        
    except ImportError:
        print("MCPTools not available in this AGNO installation")
        print("You can install it separately or use other available tools")
        return None


def workshop_menu():
    """Interactive workshop menu"""
    print("\n🎓 AGNO Framework Workshop")
    print("=" * 30)
    print("Choose an example to run:")
    print("1. Basic Agent with Gemini")
    print("2. Agent with ReasoningTools") 
    print("3. Financial Agent with YFinanceTools")
    print("4. Multi-Tool Agent")
    print("5. Agent Capability Levels")
    print("6. MCPTools Integration")
    print("7. Run All Examples")
    print("8. Advanced Examples (Multi-Agent, etc.)")
    print("9. Show Available Tools")
    print("P. Launch AGNO Playground (Interactive Web UI)")
    print("0. Exit")
    
    return input("\nEnter your choice (0-9, P): ")


def main():
    """Main workshop function"""
    print("🚀 Welcome to the AGNO Framework Workshop!")
    
    # Setup environment with enhanced validation
    print("\n🔧 Checking workshop environment...")
    if not setup_workshop_environment():
        return
    
    # Additional simple check for immediate use
    if not setup_environment():
        print("Please set up your environment variables first.")
        return
    
    while True:
        choice = workshop_menu()
        
        try:
            if choice == "1":
                example_1_basic_agent()
            elif choice == "2":
                example_2_reasoning_tools()
            elif choice == "3":
                example_3_financial_agent()
            elif choice == "4":
                example_4_multi_tool_agent()
            elif choice == "5":
                example_5_agent_levels()
            elif choice == "6":
                example_6_mcp_tools()
            elif choice == "7":
                print("\n🏃‍♂️ Running all examples...")
                example_1_basic_agent()
                example_2_reasoning_tools()
                example_3_financial_agent()
                example_4_multi_tool_agent()
                example_5_agent_levels()
                example_6_mcp_tools()
            elif choice == "8":
                try:
                    from workshop_examples import run_advanced_workshop
                    run_advanced_workshop()
                except ImportError:
                    print("❌ Advanced examples not available. Check workshop_examples.py")
            elif choice == "9":
                print_available_tools()
            elif choice.upper() == "P":
                print("\n🎮 Launching AGNO Playground...")
                try:
                    import subprocess
                    subprocess.run([sys.executable, "agno_playground.py"])
                except Exception as e:
                    print(f"❌ Failed to launch playground: {e}")
                    print("Try running directly: python agno_playground.py")
            elif choice == "0":
                print("👋 Thanks for attending the workshop!")
                break
            else:
                print("Invalid choice. Please try again.")
                
        except Exception as e:
            print(f"❌ Error running example: {str(e)}")
            print("Please check your API keys and internet connection.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
