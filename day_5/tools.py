from langchain.tools import tool
import requests

# ---------------- Calculator Tool ---------------- #

@tool
def calculator(expression: str) -> str:
    """
    Performs mathematical calculations.
    Example:
    45+20*5
    """

    try:
        result = eval(expression)
        return str(result)

    except Exception as e:
        return str(e)


# ---------------- Currency Tool ---------------- #

API_KEY = "YOUR_EXCHANGE_RATE_API_KEY"

@tool
def currency_converter(text: str) -> str:
    """
    Convert currency.

    Example Input:
    100 USD INR
    """

    try:

        amount, source, target = text.split()

        url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{source}"

        response = requests.get(url).json()

        rate = response["conversion_rates"][target]

        converted = float(amount) * rate

        return f"{amount} {source} = {converted:.2f} {target}"

    except Exception as e:
        return str(e)


# ---------------- News Tool ---------------- #

NEWS_API = "YOUR_NEWS_API_KEY"

@tool
def latest_news(topic: str) -> str:
    """
    Gives latest news.
    """

    url = f"https://newsapi.org/v2/everything?q={topic}&apiKey={NEWS_API}"

    response = requests.get(url).json()

    articles = response["articles"][:5]

    result = ""

    for i, article in enumerate(articles):

        result += f"{i+1}. {article['title']}\n"

    return result