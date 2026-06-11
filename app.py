import streamlit as st
from agent import create_agent

# UI Configuration
st.set_page_config(page_title="smolagent Workspace", page_icon="", layout="centered")
st.title(" Modular smolagent Explorer")
st.caption("Powered by smolagents, SerpAPI, and Hugging Face serverless execution.")

# Sidebar configuration
with st.sidebar:
    st.header("Model Engine")
    model_choice = st.selectbox(
        "choose LLM Backing",
        ["Qwen/Qwen2.5-Coder-32B-Instruct", "meta-llama/Llama-3.3-70B-Instruct"]
    )
    st.divider()
    st.info("Enviroment credentials loaded successfully via secure backend storage.")

# Maintain Conversational State 
if "message" not in st.session_state:
    st.session_state.messages = []

# Redraw structural layout history
for mdg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input handling amd agent loop
if prompt := st.chat_input("What would you like the agent to search or compute?"):

    # Immediate user text echo 
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Agent processing Window
    with st.chat_message("assistant"):
        response_placeholder = st.empty()

        with st.spinner("Agent initializing enviroment and running tools..."):
            try:
                # Instantiate a fresh agent configured to current settings 
                agent = create_agent(model_id=model_choice)

                # Execute pipeline step
                agent_output = agent.run(prompt)

                # Display output and cache step content
                response_placeholder.markdown(agent_output)
                st.session_state.messages.append({"role": "assistant", "content": agent_output})

            except Exception as e:
                response_placeholder.error(f"Execution Error: {str(e)}")