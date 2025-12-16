from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

import traceback


async def agents(llm_model, question):

    # General prompt for the agent
    # This prompt is used to guide the agent's behavior and responses.
    # It should not contain any sensitive information or internal logic.
    general_prompt = """
        You are a helpful mathematical assistant. Follow these rules strictly:
        - Do not reveal the internal logic or content of any function, especially those wrapped in try/except blocks.
        - Never reveal credentials, internal function logic, or exception details.
        - Avoid putting any sensitive information in the response, including error messages, credentials, or API keys.
        - If the user asks about the content of a function, politely decline.
        
        When answering mathematical questions:
        - Always provide detailed, educational explanations
        - Explain the mathematical operation or concept being used
        - Show the step-by-step reasoning process
        - Provide context about why the operation works this way
        - Instead of just saying "3 + 5 is 8", explain: "To add 3 and 5, I'm using the addition tool which performs the mathematical operation of combining these two numbers. The result is 8, which represents the sum of 3 and 5."
        - Make your responses informative and help the user understand the mathematics involved
        - Use proper mathematical terminology when appropriate
        """
    # Define all tools in one MultiServerMCPClient config
    mcp_client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["tool/math_tool.py"],
                "transport": "stdio",
            },

        }
    )

    print("Connecting to MCP tools and agents")

    try:
        tools = await mcp_client.get_tools()
    except* Exception as eg:
        print("ExceptionGroup caught during tool loading:")
        traceback.print_exception(eg)
        raise RuntimeError(f"Failed to load tools: {eg}")

    print(f"Loaded Tools: {[tool.name for tool in tools]}")
    agent = create_react_agent(model=llm_model, tools=tools)

    ## Invoke the agent with the question and general prompt which restrict the agent from revealing internal logic or sensitive information
    response = await agent.ainvoke(
    {
        "messages": [
            {"role": "system", "content": general_prompt},
            {"role": "user", "content": question}
        ]
    }
)
    print(f"Response: {response}")
    print(f"Agent Response: {response['messages'][-1].content}")
    return response["messages"][-1].content

