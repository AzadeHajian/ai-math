# 🧮 Math MCP Server with LangChain & Streamlit

A modern, modular mathematical assistant powered by **LangChain**, **LangGraph**, and **Model Context Protocol (MCP)** with an interactive Streamlit frontend. This project demonstrates how to build intelligent LLM-powered applications with tool integration, supporting multiple LLM providers (Ollama and Azure OpenAI).

<p align="center">
  <img src="./pics/01.png" alt="Math MCP Server Streamlit Interface" width="800"/>
</p>

---

## 🎯 Features

- **🔧 MCP Server Integration**: Modular math tools (add, subtract, multiply, divide, sine) via Model Context Protocol
- **🤖 Multiple LLM Support**: Seamlessly switch between Ollama and Azure OpenAI
- **💬 Interactive Chat Interface**: Clean Streamlit UI with chat history and example questions
- **📚 Educational Responses**: Detailed mathematical explanations with step-by-step reasoning
- **🔐 Security-First Design**: Prompt engineering to prevent exposure of internal logic and credentials
- **⚡ Modern Architecture**: Built with LangChain's `init_chat_model` for provider flexibility

---

## 🏗️ Architecture

```
┌─────────────────┐
│   Streamlit UI  │  (Interactive chat interface)
└────────┬────────┘
         │
    ┌────▼────┐
    │  Agent  │  (LangGraph ReAct Agent)
    └────┬────┘
         │
    ┌────▼──────────┐
    │  LangChain    │  (init_chat_model)
    │  Chat Models  │
    └────┬──────────┘
         │
    ┌────▼──────────┐
    │  MCP Client   │  (MultiServerMCPClient)
    └────┬──────────┘
         │
    ┌────▼──────────┐
    │  Math Tools   │  (FastMCP Server)
    └───────────────┘
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- [Ollama](https://ollama.ai/) installed and running (or Azure OpenAI credentials)
- A local Ollama model (e.g., `llama3.2`)

### Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd math
```

2. **Create and activate virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate.fish  # or .venv/bin/activate for bash
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment (optional for Azure OpenAI)**

For **Ollama**: No configuration needed - Ollama runs locally without credentials.

For **Azure OpenAI**: Create a `.env` file with your Azure credentials:
```bash
cp .env.example .env
```

Edit `.env` with your Azure OpenAI credentials:
```bash
## Azure OpenAI configuration
AZURE_OPENAI_API_KEY="your-api-key"
AZURE_OPENAI_ENDPOINT="https://YOUR_RESOURCE_NAME.openai.azure.com/"
AZURE_OPENAI_DEPLOYMENT="gpt-35-turbo"  # Your deployment name
AZURE_OPENAI_API_VERSION="2023-05-15"
```

### Running the Application

```bash
streamlit run main.py
```

The app will open in your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
math/
├── main.py                  # Streamlit frontend application
├── mcp_server/
│   ├── __init__.py
│   └── client.py           # MCP client and agent logic
├── tool/
│   └── math_tool.py        # MCP math tools server (FastMCP)
├── requirements.txt        # Python dependencies
├── pics/
│   └── 01.png             # Screenshot
├── .env.example           # Environment variables template
└── README.md              # This file
```

---

## 🔧 Available Math Tools

The MCP server provides the following mathematical operations:

| Tool | Description | Example |
|------|-------------|---------|
| `add` | Sum of two numbers | `add(5, 3) → 8` |
| `subtract` | Difference of two numbers | `subtract(10, 4) → 6` |
| `multiply` | Product of two numbers | `multiply(6, 7) → 42` |
| `divide` | Quotient of two numbers | `divide(20, 5) → 4.0` |
| `sine` | Sine of a number (radians) | `sine(3.14) → 0.0015926...` |

---

## 💡 Usage Examples

Ask questions in natural language:

- "What is 42 plus 58?"
- "Multiply 12 by 15"
- "Calculate the sine of 3.14"
- "Divide 100 by 4"
- "What's 25 minus 13?"

The agent will use the appropriate MCP tools and provide detailed, educational explanations.

---

## 🔐 Security Features

This application prioritizes security through **prompt engineering**:

### System Prompt Security Rules

Every LLM interaction includes security guidelines that:
- ✅ Prevent exposure of internal function logic
- ✅ Hide credentials and API keys
- ✅ Block revealing exception traces
- ✅ Refuse requests for implementation details

### Educational vs Security Balance

The system is designed to:
- **Educate**: Provide detailed mathematical explanations with step-by-step reasoning
- **Protect**: Never reveal internal implementation details or sensitive information

Example response:
> "To add 3 and 5, I'm using the addition tool which performs the mathematical operation of combining these two numbers. The result is 8, which represents the sum of 3 and 5."

*(No mention of Python code, function internals, or system architecture)*

### Benefits

- **Zero Code Changes**: Security enforced at the prompt level
- **Defense in Depth**: Layered protection for sensitive information
- **Compliance Ready**: Helps meet security audit requirements

---

## 🔄 Switching LLM Providers

### Using Ollama (Default)

**No credentials required** - Ollama runs locally on your machine.

1. Start Ollama: `ollama serve`
2. Pull a model: `ollama pull llama3.2`
3. Select "Ollama" in the Streamlit sidebar
4. Configure model name and base URL (default: `http://localhost:11434`)

### Using Azure OpenAI

**Azure OpenAI credentials required** - Add your credentials to `.env` file:

```bash
## Azure OpenAI configuration
AZURE_OPENAI_API_KEY="your-api-key"
AZURE_OPENAI_ENDPOINT="https://YOUR_RESOURCE_NAME.openai.azure.com/"
AZURE_OPENAI_DEPLOYMENT="gpt-35-turbo"
AZURE_OPENAI_API_VERSION="2023-05-15"
```

Then in the Streamlit app:
1. Select "Azure OpenAI" in the sidebar
2. Enter your Azure deployment name (e.g., `gpt-35-turbo`, `gpt-4`)
3. Enter your Azure endpoint URL
4. Enter your Azure API key
5. Optionally adjust the API version

The same codebase works with both providers thanks to LangChain's `init_chat_model` abstraction.

---

## 🛠️ Development

### Adding New Math Tools

Edit `tool/math_tool.py` and add new functions with the `@mcp.tool()` decorator:

```python
@mcp.tool()
def power(base: float, exponent: float) -> float:
    """Calculate base raised to the power of exponent."""
    print(f"Server received power request: {base}, {exponent}")
    return base ** exponent
```

The MCP client will automatically discover and expose new tools to the agent.

### Customizing the Agent Prompt

Modify the `general_prompt` in `mcp_server/client.py` to change agent behavior:

```python
general_prompt = """
    You are a helpful mathematical assistant...
    [Add your custom instructions here]
"""
```

### Debugging with MCP Inspector

Use the [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) to debug your MCP server:

```bash
npx @modelcontextprotocol/inspector python tool/math_tool.py
```

---

## 📦 Dependencies

Key packages:
- `streamlit` - Interactive web interface
- `langchain` - LLM framework and chat model initialization
- `langchain-ollama` - Ollama integration
- `langchain-azure` - Azure OpenAI integration
- `langgraph` - Agent orchestration with ReAct pattern
- `langchain-mcp-adapters` - MCP client for LangChain
- `fastmcp` - MCP server implementation
- `langchain-core` - Core LangChain abstractions

See `requirements.txt` for full list.

---

## 🧪 Testing

### Test the MCP Server Standalone

```bash
python tool/math_tool.py
```

Then interact with it using MCP Inspector or directly via stdio.

### Test Individual Operations

In a Python shell:
```python
import asyncio
from mcp_server.client import agents
from langchain.chat_models import init_chat_model

llm = init_chat_model(model="llama3.2", model_provider="ollama")
result = asyncio.run(agents(llm, "What is 10 plus 5?"))
print(result)
```

---

## 🐛 Troubleshooting

### "Cannot import name 'ClientSession' from 'mcp'"

This happens when Python confuses your local `mcp_server` directory with the installed `mcp` package. Solution: Use a different name (which we already did: `mcp_server`).

### "ModuleNotFoundError: No module named 'langchain'"

Install the full langchain package:
```bash
pip install langchain
```

### Ollama Connection Error

Make sure Ollama is running:
```bash
ollama serve
```

And that the model is installed:
```bash
ollama pull llama3.2
```

---

## 📝 License

[Add your license here]

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 🙏 Acknowledgments

- Built with [LangChain](https://www.langchain.com/)
- Powered by [Model Context Protocol](https://modelcontextprotocol.io/)
- UI with [Streamlit](https://streamlit.io/)
- LLM providers: [Ollama](https://ollama.ai/) & [Azure OpenAI](https://azure.microsoft.com/en-us/products/ai-services/openai-service)

---

## 📚 Learn More

- [LangChain Documentation](https://python.langchain.com/)
- [Model Context Protocol Docs](https://modelcontextprotocol.io/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)

---

**Made with ❤️ using LangChain, MCP, and Streamlit**
