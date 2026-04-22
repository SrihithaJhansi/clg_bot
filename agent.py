from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from tools import *

llm = ChatOllama(model="qwen2.5:1.5b")

prompt = ChatPromptTemplate.from_template("""
You are a stock assistant.

Classify the query into:
price, history, fundamentals, compare, news

Also extract the stock ticker.

Rules:
- Use .NS for Indian stocks (TCS.NS, INFY.NS)
- Only return clean output

Query: {query}

Respond EXACTLY like:
intent: price
ticker: TCS.NS
""")


chain = prompt | llm | StrOutputParser()


def handle_query(query):
    try:
        result = chain.invoke({"query": query}).lower()

        intent = None
        ticker = None

        for line in result.split("\n"):
            if "intent:" in line:
                intent = line.split("intent:")[1].strip()
            if "ticker:" in line:
                ticker = line.split("ticker:")[1].strip()

        if not intent or not ticker:
            return "Could not understand query."

        if intent == "price":
            return get_stock_price(ticker)

        elif intent == "history":
            return get_historical_data(ticker)

        elif intent == "fundamentals":
            return get_stock_fundamentals(ticker)

        elif intent == "compare":
            return compare_stocks(["TCS.NS", "INFY.NS"])

        elif intent == "news":
            return get_stock_news(ticker)

        return "Invalid intent"

    except Exception as e:
        return f"Error: {e}"