# Agentic AI Task Assistant

An AI-powered task assistant built with Python, LangGraph and Streamlit. It can answer general questions, search the web for information, perform calculations and help break complex goals into practical steps.

## Features

- **General Q&A:** Answers everyday questions using Google Gemini.
- **Web Search:** Uses Tavily to retrieve information from the web.
- **Calculator:** Performs mathematical calculations using a custom calculator tool.
- **Conversation History:** Maintains context across questions during a chat session.
- **Task Planning:** Helps organize goals into smaller, actionable steps.
- **Source Links:** Displays web sources used in search-based answers.
- **Clear Chat:** Allows users to reset the current conversation.

## Tech Stack

- Python
- Streamlit
- LangChain
- LangGraph
- Google Gemini API
- Tavily Search API
- Python AST module

## Project Structure

```text
agentic-ai-task-assistant/
│
├── src/
│   ├── __init__.py
│   ├── agent.py
│   └── config.py
│
├── tools/
│   ├── search_tool.py
│   └── calculator_tool.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup and Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/agentic-ai-task-assistant.git
cd agentic-ai-task-assistant
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your API keys:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

5. Run the application:

```bash
streamlit run app.py
```

## How It Works

The application uses a LangGraph ReAct agent powered by Google Gemini. Based on the user's question, the agent can respond directly or call an appropriate tool.

- Tavily Search retrieves relevant web information.
- The custom calculator evaluates mathematical expressions.
- Conversation history is passed to the agent to support follow-up questions.
- Streamlit provides the interactive chat interface.

## Future Improvements

- Add more useful tools.
- Improve conversation memory.
- Add support for exporting task plans.
- Improve error handling and response formatting.

## Security

API keys are stored in environment variables and should never be committed to the repository. Use `.env.example` as a template.
