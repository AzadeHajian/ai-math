import streamlit as st
import asyncio
from mcp_server.client import agents
from langchain.chat_models import init_chat_model


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []


def main():
    st.title("🧮 Math MCP Server Client")
    st.markdown("Ask me to perform math calculations using the MCP server!")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("Configuration")
        
        # LLM Model selection
        llm_provider = st.selectbox(
            "Select LLM Provider",
            ["Ollama", "Azure OpenAI"]
        )
        
        if llm_provider == "Ollama":
            model_name = st.text_input("Ollama Model", value="llama3.2")
            base_url = st.text_input("Ollama Base URL", value="http://localhost:11434")
        elif llm_provider == "Azure OpenAI":
            azure_deployment = st.text_input("Azure Deployment Name", value="gpt-35-turbo")
            azure_endpoint = st.text_input("Azure Endpoint", value="https://YOUR_RESOURCE_NAME.openai.azure.com/")
            azure_api_key = st.text_input("Azure API Key", type="password")
            azure_api_version = st.text_input("Azure API Version", value="2023-05-15")
        
        st.divider()
        
        # Clear chat button
        if st.button("Clear Chat History"):
            st.session_state.messages = []
            st.rerun()
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask a math question (e.g., 'What is 25 + 37?')"):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Display assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    # Initialize LLM using init_chat_model
                    if llm_provider == "Ollama":
                        llm_model = init_chat_model(
                            model=model_name,
                            model_provider="ollama",
                            base_url=base_url
                        )
                    elif llm_provider == "Azure OpenAI":
                        llm_model = init_chat_model(
                            model=azure_deployment,
                            model_provider="azure-openai",
                            azure_endpoint=azure_endpoint,
                            azure_api_key=azure_api_key,
                            azure_api_version=azure_api_version
                        )
                    
                    # Call the agent
                    response = asyncio.run(agents(llm_model, prompt))
                    
                    # Display and save response
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                except Exception as e:
                    error_msg = f"Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    # Examples in sidebar
    with st.sidebar:
        st.divider()
        st.header("Example Questions")
        examples = [
            "What is 42 + 58?",
            "Multiply 12 by 15",
            "What is the sine of 3.14?",
            "Divide 100 by 4",
            "Calculate 25 - 13"
        ]
        
        for example in examples:
            if st.button(example, key=example):
                st.session_state.messages.append({"role": "user", "content": example})
                st.rerun()


if __name__ == "__main__":
    main()
