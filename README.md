# Agentic AI Task Assistant

An AI-powered task assistant built using Python, LangGraph and Streamlit. The application uses Google Gemini to understand user queries and can call external tools to search the web and perform mathematical calculations.

It also supports conversational follow-ups and helps users break complex goals into practical, actionable steps.

## Features

- **AI-powered Q&A:** Answers general questions using Google Gemini.
- **Web Search:** Retrieves relevant information from the internet using Tavily Search.
- **Calculator Tool:** Performs mathematical calculations using a custom Python calculator.
- **Conversation History:** Maintains context across multiple messages within a chat session.
- **Task Planning:** Breaks complex goals into smaller and actionable steps.
- **Source References:** Displays clickable links to sources returned by web search.
- **Clear Chat:** Allows users to reset the conversation.

## Screenshots

### Home Screen

![Home Screen](SCREENSHOTS/HOME.png)

### Chat Interface

![Chat Interface - Part 1](SCREENSHOTS/CHAT_PART1.png)

![Chat Interface - Part 2](SCREENSHOTS/CHAT_PART2.png)

![Chat Interface - Part 3](SCREENSHOTS/CHAT_PART3.png)

![Chat Interface - Part 4](SCREENSHOTS/CHAT_PART4.png)

### Web Search

![Web Search - Part 1](SCREENSHOTS/WEB_SEARCH_PART1.png)

![Web Search - Part 2](SCREENSHOTS/WEB_SEARCH_PART2.png)

![Web Search - Part 3](SCREENSHOTS/WEB_SEARCH_PART3.png)

![Web Search - Part 4](SCREENSHOTS/WEB_SEARCH_PART4.png)

## Tech Stack

- **Language:** Python
- **Frontend:** Streamlit
- **Agent Framework:** LangChain and LangGraph
- **LLM:** Google Gemini API
- **Web Search:** Tavily Search API
- **Calculator:** Python AST module
- **Configuration:** Python Dotenv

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
├── SCREENSHOTS/
│   ├── HOME.png
│   ├── CHAT_PART1.png
│   ├── CHAT_PART2.png
│   ├── CHAT_PART3.png
│   ├── CHAT_PART4.png
│   ├── WEB_SEARCH_PART1.png
│   ├── WEB_SEARCH_PART2.png
│   ├── WEB_SEARCH_PART3.png
│   └── WEB_SEARCH_PART4.png
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/rahulyadavkr2006-pixel/agentic-ai-task-assistant.git
cd agentic-ai-task-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root directory and add your API keys:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your default browser.

## How It Works

The application uses a ReAct agent built with LangGraph and powered by Google Gemini.

When a user submits a question:

1. The agent interprets the user's query.
2. It decides whether to answer directly or use an available tool.
3. For web-related queries, it calls the Tavily Search tool to retrieve relevant information.
4. For mathematical queries, it uses the custom calculator tool.
5. The agent generates a response based on the available information.
6. Previous conversation messages are passed back to the agent to support contextual follow-up questions.

Streamlit handles the user interface, chat history and display of search sources.

## Future Improvements

- Integrate additional tools for everyday tasks.
- Improve long-term conversation memory.
- Add task-plan export functionality.
- Improve error handling and response formatting.

## Security

API keys are stored in environment variables using a `.env` file.

Never commit real API keys to GitHub. Use `.env.example` as a reference for the required environment variables.
