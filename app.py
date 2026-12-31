
import streamlit as st

from src.agent import create_agent, run_agent


st.set_page_config(
    page_title="Agentic AI Task Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Agentic AI Task Assistant")
st.caption("An AI assistant that can search the web and perform calculations.")


# Initialize agent
if "agent" not in st.session_state:
    with st.spinner("Initializing AI assistant..."):
        st.session_state.agent = create_agent()


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Welcome message
if not st.session_state.messages:
    st.info(
        """
        Welcome! 👋 I'm your AI Task Assistant.

        You can ask me to:

        - 🔍 Search for information on the web.
        - 🧮 Perform mathematical calculations.
        - 📅 Create study plans and task schedules.
        - 💬 Answer general questions.
        """
    )


# Clear Chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):
            with st.expander("Sources"):
                for source in message["sources"]:
                    st.markdown(
                        f"- [{source['title']}]({source['url']})"
                    )


# Chat input
question = st.chat_input("Ask me anything...")


if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = run_agent(
                    st.session_state.agent,
                    question,
                    st.session_state.messages[:-1]
                )

                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                if sources:
                    with st.expander("Sources"):
                        for source in sources:
                            st.markdown(
                                f"- [{source['title']}]({source['url']})"
                            )

                elif "search" in question.lower():
                    st.caption("No source links were returned.")

            except Exception as e:
                answer = f"Something went wrong: {e}"
                sources = []
                st.error(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })
