# AGNO Framework Workshop 🤖

Welcome to the **AGNO Framework Workshop**! This interactive workshop demonstrates how to build powerful multi-agent systems using the AGNO framework with Google's Gemini AI and various specialized tools.

## 🎯 What You'll Learn

- **Basic AGNO Agent Setup**: Create and configure agents with Gemini
- **ReasoningTools**: Mathematical and logical problem solving
- **YFinanceTools**: Financial data analysis and stock market insights  
- **WebTools**: Web search and information gathering
- **Multi-Tool Integration**: Combining multiple tools for complex tasks
- **Agent Capability Levels**: Understanding different agent sophistication levels
- **MCPTools**: Model Context Protocol integration (if available)

## 🚀 Quick Start

### 1. Installation

```bash
# Install dependencies
pip install -e .

# Or install individually
pip install agno google-generativeai yfinance python-dotenv requests beautifulsoup4
```

### 2. Environment Setup

Create a `.env` file in the project root with your API keys:

```env
# Required: Gemini API Key from Google AI Studio
GEMINI_API_KEY=your_gemini_api_key_here

# Optional: Web search API keys (for enhanced web tools)
SERPER_API_KEY=your_serper_key_here
```

#### 🔑 Getting Your Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Click "Get API Key" and create a new key
4. Copy the key to your `.env` file

### 3. Run the Workshop

```bash
# Interactive workshop examples
python main.py

# Or launch the AGNO Playground (Web UI)
python agno_playground.py

# Quick launcher with setup assistance
python launch_playground.py
```

## 📚 Workshop Examples

### Example 1: Basic Agent 🤖
```python
agent = Agent(
    name="WorkshopBot",
    model="gemini-2.0-flash", 
    instructions="You are a helpful AI assistant in a workshop setting."
)
response = agent.run("Explain what AGNO framework is in 2 sentences.")
```

### Example 2: Mathematical Reasoning 🧮
```python
math_agent = Agent(
    name="MathBot",
    model="gemini-2.0-flash",
    tools=[ReasoningTools()],
    instructions="Solve mathematical problems step by step."
)
```

### Example 3: Financial Analysis 📊
```python
finance_agent = Agent(
    name="FinanceAnalyst", 
    model="gemini-2.0-flash",
    tools=[YFinanceTools()],
    instructions="Analyze financial data and provide insights."
)
```

### Example 4: Multi-Tool Agent 🛠️
```python
multi_agent = Agent(
    name="SuperAnalyst",
    model="gemini-2.0-flash", 
    tools=[ReasoningTools(), YFinanceTools(), WebTools()],
    instructions="Use multiple tools for comprehensive analysis."
)
```

## 🎚️ Agent Capability Levels

Based on the AGNO documentation, agents can be classified into different levels:

- **Level 1**: Basic conversational agents
- **Level 2**: Agents with simple tool access
- **Level 3**: Enhanced agents with reasoning capabilities
- **Level 4**: Multi-tool agents with complex reasoning
- **Level 5**: Advanced agents with self-modification capabilities

## 🔧 Available Tools

### Core Tools
- **ReasoningTools**: Mathematical calculations, logical reasoning
- **YFinanceTools**: Stock data, financial metrics, market analysis
- **WebTools**: Web search, information gathering

### Advanced Tools (Optional)
- **MCPTools**: Model Context Protocol integration
- **Custom Tools**: Create your own specialized tools

## 📖 AGNO Framework Overview

AGNO (Autonomous Generated Natural Operations) is a Python framework for building multi-agent systems that can:

- **Coordinate Multiple Agents**: Create teams of specialized agents
- **Use Specialized Tools**: Integrate with financial, web, and reasoning tools
- **Handle Complex Tasks**: Break down problems across multiple agents
- **Scale Dynamically**: Add or remove agents based on task requirements

### Key Features
- 🎯 **Model Agnostic**: Works with Gemini, Claude, GPT, and more
- 🛠️ **Rich Tool Ecosystem**: Pre-built tools for common tasks
- 🔄 **Multi-Agent Coordination**: Agents can work together
- 📊 **Built-in Monitoring**: Track agent performance and tool usage
- 🔌 **Extensible**: Easy to add custom tools and agents

## 🎓 Workshop Structure

```
🚀 Welcome → Environment Setup → Interactive Menu
├── 🤖 Basic Agent (Gemini integration)
├── 🧮 ReasoningTools (Mathematical operations)  
├── 📊 Financial Agent (YFinance integration)
├── 🛠️ Multi-Tool Agent (Combined capabilities)
├── 🎚️ Agent Levels (Capability comparison)
├── 🔧 MCPTools (Advanced integration)
└── 🎮 AGNO Playground (Interactive Web UI)
```

## 🎮 AGNO Playground

The workshop includes a full **AGNO Playground** - an interactive web interface for chatting with multiple specialized agents:

### Features
- 🌐 **Web Interface**: Beautiful browser-based chat interface
- 🤖 **Multiple Agents**: 6 specialized agents with different capabilities
- 🛠️ **Tool Integration**: Real-time tool usage visualization
- 💾 **Local Storage**: SQLite database for conversation history
- 🔒 **Privacy**: No external data collection (monitor=False)

### Available Agents
1. **GeneralAssistant** - General Q&A and help
2. **MathGenius** - Mathematical reasoning and calculations
3. **FinanceExpert** - Stock market analysis and financial data
4. **ResearchSpecialist** - Web research and information gathering
5. **SuperAnalyst** - Multi-tool comprehensive analysis
6. **CreativeWriter** - Creative writing and brainstorming

### Launch Options
```bash
# Full playground with all agents
python agno_playground.py

# Quick launcher with setup help
python launch_playground.py

# From main workshop menu (option P)
python main.py
```

Access the playground at: **http://localhost:7777**

## 🏗️ Project Structure

The workshop is now organized into specialized modules:

```
Workshop/
├── agents/                    # Individual specialist agents
│   ├── research_agent.py     # Web search & information gathering
│   ├── finance_agent.py      # Market data & financial analysis  
│   ├── content_agent.py      # Creative writing & content creation
│   └── analysis_agent.py     # Mathematical reasoning & data analysis
├── teams/                     # Coordinated multi-agent teams
│   ├── research_team.py      # Research + Analysis + Content
│   ├── business_team.py      # Research + Finance + Analysis
│   └── creative_team.py      # Content + Research + Analysis
├── workflows/                 # Complex multi-step processes
│   ├── market_analysis_workflow.py    # Market research → Financial analysis → Risk assessment → Recommendations
│   ├── content_pipeline_workflow.py   # Research → Creation → Analysis → Review
│   └── research_report_workflow.py    # Information gathering → Data analysis → Report writing → Executive summary
├── working_playground.py      # Main playground with all components
├── test_components.py         # Test individual components
└── main.py                   # Original workshop examples
```

## 🎯 Component Types

### 🤖 Individual Agents
- **Research Specialist**: Web search, fact-checking, information gathering
- **Finance Expert**: Stock data, market analysis, financial metrics
- **Content Creator**: Creative writing, storytelling, content development  
- **Data Analyst**: Mathematical calculations, statistical analysis

### 👥 Coordinated Teams
- **Research Investigation Team**: Multi-agent research projects
- **Business Intelligence Team**: Market research + financial analysis
- **Creative Content Team**: Content strategy with research backing

### 🔄 AGNO Workflows (NEW!)
- **Market Analysis Workflow**: Real AGNO workflow with multi-agent investment analysis
- **Content Pipeline Workflow**: Research → Create → Optimize → Publish  
- **Research Report Workflow**: Comprehensive report generation

**Note**: These are now proper AGNO Workflow classes that inherit from `Workflow`, not Teams!

## 🚀 Quick Commands

```bash
# Test all components
uv run test_components.py

# Launch comprehensive playground
uv run working_playground.py

# Run real AGNO workflow example (NEW!)
uv run run_workflow_example.py

# Original workshop examples  
uv run main.py
```

## 🤔 Common Issues & Solutions

### API Key Issues
```bash
# Error: GEMINI_API_KEY not found
# Solution: Check your .env file and ensure the key is correct
```

### Rate Limiting Issues
```bash
# Error: Too many requests to Gemini API
# Solution: The workshop includes automatic rate limiting:
#   - Exponential backoff enabled
#   - 2s delays between agent retries
#   - 3s delays between team responses
```

### Import Errors
```bash
# Error: No module named 'agno'
# Solution: pip install agno
```

### Tool Errors
```bash
# Error: MCPTools not available
# Solution: This is normal - MCPTools are optional
```

## 🔗 Useful Links

- [AGNO Documentation](https://agno.readthedocs.io/)
- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Documentation](https://ai.google.dev/)
- [YFinance Documentation](https://pypi.org/project/yfinance/)

## 🏆 Next Steps

After completing this workshop, try:

1. **Create Custom Tools**: Build your own specialized tools
2. **Multi-Agent Systems**: Design agent teams for complex tasks
3. **Production Deployment**: Scale your agents for real applications
4. **Advanced Features**: Explore memory, persistence, and monitoring

## 🤝 Contributing

Feel free to enhance this workshop by:
- Adding new examples
- Improving documentation  
- Creating additional tools
- Sharing your agent implementations

---

**Happy Agent Building!** 🎉

*This workshop demonstrates the power of AGNO for creating intelligent, tool-enabled agents that can solve complex real-world problems.*
