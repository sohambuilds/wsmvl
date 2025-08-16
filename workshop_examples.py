"""
Additional Workshop Examples - Advanced AGNO Patterns
====================================================

This file contains more advanced examples and patterns for the AGNO workshop.
These examples demonstrate more sophisticated use cases and agent interactions.
"""

from agno import Agent
from agno.tools import ReasoningTools, YFinanceTools, WebTools
import asyncio


def multi_agent_collaboration_example():
    """Advanced Example: Multiple agents working together"""
    print("\n🤝 Multi-Agent Collaboration Example")
    print("=" * 50)
    
    # Research Agent - Gathers information
    researcher = Agent(
        name="Researcher",
        model="gemini-2.0-flash",
        instructions="""You are a research specialist. Your job is to gather comprehensive 
        information about topics using web search and other tools. Provide factual, 
        well-sourced information.""",
        tools=[WebTools()],
        show_tool_calls=True
    )
    
    # Analyst Agent - Analyzes data  
    analyst = Agent(
        name="Analyst",
        model="gemini-2.0-flash", 
        instructions="""You are a data analyst. Take research findings and perform 
        mathematical analysis, identify trends, and draw insights. Use reasoning tools 
        for calculations.""",
        tools=[ReasoningTools(), YFinanceTools()],
        show_tool_calls=True
    )
    
    # Coordinator Agent - Orchestrates the workflow
    coordinator = Agent(
        name="Coordinator",
        model="gemini-2.0-flash",
        instructions="""You are a project coordinator. You delegate tasks to other agents,
        compile their results, and provide final recommendations. You don't use tools directly
        but coordinate between agents.""",
        show_tool_calls=True
    )
    
    # Simulate multi-agent workflow
    topic = "Tesla's impact on the electric vehicle market"
    
    print(f"🎯 Analyzing: {topic}")
    
    # Step 1: Research phase
    print("\n📋 Step 1: Research Phase")
    research_query = f"Research recent developments and market data about {topic}"
    research_result = researcher.run(research_query)
    print(f"Research Summary: {research_result.content[:200]}...")
    
    # Step 2: Analysis phase
    print("\n📊 Step 2: Analysis Phase")
    analysis_query = f"""Based on this research: {research_result.content}
    
    Analyze the financial implications and calculate:
    1. Tesla's market share change over the past year
    2. Compare Tesla's stock performance to EV market indices
    3. Identify key growth metrics
    """
    analysis_result = analyst.run(analysis_query)
    print(f"Analysis Summary: {analysis_result.content[:200]}...")
    
    # Step 3: Coordination phase
    print("\n🎯 Step 3: Final Recommendations")
    final_query = f"""As a coordinator, compile these findings:
    
    Research: {research_result.content}
    Analysis: {analysis_result.content}
    
    Provide 3 key insights and 2 strategic recommendations."""
    
    final_result = coordinator.run(final_query)
    print(f"Final Report: {final_result.content}")
    
    return researcher, analyst, coordinator


def agent_memory_example():
    """Example: Agent with conversation memory"""
    print("\n🧠 Agent Memory Example")
    print("=" * 50)
    
    # Create agent with memory
    memory_agent = Agent(
        name="MemoryBot",
        model="gemini-2.0-flash",
        instructions="""You are an assistant with perfect memory. Remember all previous 
        conversations and refer back to them when relevant. Build context over time.""",
        tools=[ReasoningTools()],
        show_tool_calls=True
    )
    
    # Multi-turn conversation
    conversations = [
        "My name is Alice and I work at a tech startup.",
        "We're planning to analyze our user growth. We had 1000 users in January.",
        "In February we had 1500 users, and in March we had 2100 users.",
        "What's our month-over-month growth rate? And what can you tell me about our growth pattern?"
    ]
    
    for i, message in enumerate(conversations, 1):
        print(f"\n💬 Turn {i}: {message}")
        response = memory_agent.run(message)
        print(f"🤖 Response: {response.content}")
    
    return memory_agent


def custom_tool_example():
    """Example: Creating a custom tool for the agent"""
    print("\n🔧 Custom Tool Example")
    print("=" * 50)
    
    # Custom tool definition (simplified)
    class WeatherTools:
        """Mock weather tool for demonstration"""
        
        def get_weather(self, city: str) -> str:
            """Get weather information for a city"""
            # This is a mock implementation
            return f"Weather in {city}: 72°F, Sunny, Light breeze"
        
        def get_forecast(self, city: str, days: int = 5) -> str:
            """Get weather forecast"""
            return f"{days}-day forecast for {city}: Mostly sunny with temperatures 70-75°F"
    
    # Note: In real AGNO, you'd register this tool properly
    # This is a simplified demonstration
    
    print("🌤️  Custom WeatherTools created!")
    print("In a real implementation, you would:")
    print("1. Inherit from AGNO's base tool class")
    print("2. Implement proper tool registration")
    print("3. Add error handling and validation")
    print("4. Connect to real weather APIs")
    
    return WeatherTools()


def error_handling_example():
    """Example: Robust error handling in agent interactions"""
    print("\n🛡️  Error Handling Example")
    print("=" * 50)
    
    robust_agent = Agent(
        name="RobustBot",
        model="gemini-2.0-flash",
        instructions="""You are a robust assistant that handles errors gracefully. 
        If a tool fails, explain what happened and suggest alternatives. 
        Always try to be helpful even when things go wrong.""",
        tools=[ReasoningTools(), YFinanceTools()],
        show_tool_calls=True
    )
    
    # Test with potentially problematic queries
    test_queries = [
        "Get stock data for a company that doesn't exist: FAKECO",
        "Calculate the square root of -1 using real numbers",
        "What's the weather like on Mars today?",
    ]
    
    for query in test_queries:
        print(f"\n🧪 Testing: {query}")
        try:
            response = robust_agent.run(query)
            print(f"✅ Response: {response.content}")
        except Exception as e:
            print(f"❌ Error caught: {str(e)}")
            print("Agent should handle this gracefully")
    
    return robust_agent


def performance_monitoring_example():
    """Example: Monitoring agent performance and tool usage"""
    print("\n📈 Performance Monitoring Example")
    print("=" * 50)
    
    monitor_agent = Agent(
        name="MonitoredBot",
        model="gemini-2.0-flash",
        instructions="You are an agent whose performance is being monitored.",
        tools=[ReasoningTools(), YFinanceTools()],
        show_tool_calls=True
    )
    
    # Simulate monitoring (in real usage, you'd have proper metrics)
    print("🔍 Monitoring agent performance:")
    print("- Tool usage frequency")
    print("- Response time")
    print("- Success/failure rates")
    print("- User satisfaction scores")
    
    # Example query with timing
    import time
    start_time = time.time()
    
    response = monitor_agent.run("Calculate the compound annual growth rate of a $1000 investment that becomes $1500 over 3 years")
    
    end_time = time.time()
    response_time = end_time - start_time
    
    print(f"📊 Metrics:")
    print(f"   - Response Time: {response_time:.2f} seconds")
    print(f"   - Tools Used: ReasoningTools")
    print(f"   - Success: ✅")
    print(f"   - Response Length: {len(response.content)} characters")
    
    return monitor_agent


def workshop_advanced_menu():
    """Menu for advanced workshop examples"""
    print("\n🎓 Advanced AGNO Workshop Examples")
    print("=" * 40)
    print("Choose an advanced example:")
    print("1. Multi-Agent Collaboration")
    print("2. Agent Memory & Context")
    print("3. Custom Tool Creation")
    print("4. Error Handling Patterns")
    print("5. Performance Monitoring")
    print("6. Run All Advanced Examples")
    print("0. Back to Main Workshop")
    
    return input("\nEnter your choice (0-6): ")


def run_advanced_workshop():
    """Run the advanced workshop examples"""
    while True:
        choice = workshop_advanced_menu()
        
        try:
            if choice == "1":
                multi_agent_collaboration_example()
            elif choice == "2":
                agent_memory_example()
            elif choice == "3":
                custom_tool_example()
            elif choice == "4":
                error_handling_example()
            elif choice == "5":
                performance_monitoring_example()
            elif choice == "6":
                print("\n🏃‍♂️ Running all advanced examples...")
                multi_agent_collaboration_example()
                agent_memory_example()
                custom_tool_example()
                error_handling_example()
                performance_monitoring_example()
            elif choice == "0":
                break
            else:
                print("Invalid choice. Please try again.")
                
        except Exception as e:
            print(f"❌ Error running advanced example: {str(e)}")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    print("🚀 Running Advanced AGNO Workshop Examples")
    run_advanced_workshop()
