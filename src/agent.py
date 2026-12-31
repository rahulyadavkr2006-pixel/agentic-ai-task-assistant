
import json

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

from src.config import GOOGLE_API_KEY
from tools.search_tool import get_search_tool
from tools.calculator_tool import calculator


def create_agent():
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )

    search_tool = get_search_tool()

    agent = create_react_agent(
        model=llm,
        tools=[search_tool, calculator],
        prompt=(
            "You are a helpful AI task assistant. "
            "Use web search when current or external information is needed. "
            "Use the calculator for mathematical calculations. "
            "Answer general questions directly. "
            "Keep answers clear and practical."
        )
    )

    return agent


def run_agent(agent, question: str, history=None):
    messages = history or []
    messages.append({"role": "user", "content": question})

    response = agent.invoke({"messages": messages})

    answer = response["messages"][-1].content

    if isinstance(answer, list):
        answer = "\n\n".join(
            item.get("text", "")
            for item in answer
            if isinstance(item, dict) and item.get("type") == "text"
        )

    sources = []
    seen_urls = set()

    def extract_sources(data):
        if isinstance(data, str):
            try:
                data = json.loads(data)
            except (ValueError, TypeError):
                return

        if isinstance(data, dict):
            url = data.get("url")

            if url:
                url = url.split("#")[0].rstrip("/")
                if url and url not in seen_urls:
                    seen_urls.add(url)
                    sources.append({
                        "title": data.get("title", "Search result"),
                        "url": url
                    })

            for value in data.values():
                if isinstance(value, (dict, list, str)):
                    extract_sources(value)

        elif isinstance(data, list):
            for item in data:
                extract_sources(item)

    for message in response["messages"]:
        if getattr(message, "type", "") == "tool":
            extract_sources(message.content)
            extract_sources(getattr(message, "artifact", None))

    return {
        "answer": answer,
        "sources": sources[:5],
        "messages": response["messages"]
    }
