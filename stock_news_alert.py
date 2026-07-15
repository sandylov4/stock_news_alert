import requests
import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
PRICE_CHANGE_PERCENTAGE = 5

stock_api = os.environ.get("STOCK_API")
news_api = os.environ.get("NEWS_API")

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
sender = os.environ.get("SENDER")
verified_number = os.environ.get("VERIFIED_NUMBER")

required = [
    stock_api,
    news_api,
    account_sid,
    auth_token,
    sender,
    verified_number,
]

#checking if all required information is present to prevent errors
if not all(required):
    raise ValueError("Missing one or more environment variables.")

stock_parameters = {
    "function" : "TIME_SERIES_DAILY",
    "symbol" : STOCK_NAME,
    "apikey" : stock_api
}

news_parameters = {
    "language" : "en",
    "sortBy" : "popularity",
    "apiKey" : news_api,
    "qInTitle" : COMPANY_NAME
}

response = requests.get(url=STOCK_ENDPOINT, params=stock_parameters)
response.raise_for_status()
data = response.json()["Time Series (Daily)"]
data_list = [value for (key, value) in data.items()]

yest_close = float(data_list[0]["4. close"])
before_yest_close = float(data_list[1]["4. close"])

diff = yest_close - before_yest_close
percent_change = abs(diff / before_yest_close) * 100

#If percent change is greater than 5%, send the message
if percent_change >= PRICE_CHANGE_PERCENTAGE:
    news_response = requests.get(url=NEWS_ENDPOINT, params=news_parameters)
    news_response.raise_for_status()
    news_data = news_response.json()["articles"]
    top_three_articles = news_data[:3]

    client = Client(account_sid, auth_token)
    for article in top_three_articles:
        title = article["title"]
        description = article["description"]
        if yest_close > before_yest_close:
            message = client.messages \
                .create(
                body=f"{STOCK_NAME}: 🔺{percent_change:.2f}%\n{title}: {description}",
                from_=sender,
                to=verified_number
            )
        else:
            message = client.messages \
                .create(
                body=f"{STOCK_NAME}: 🔻{percent_change:.2f}%\n{title}: {description}",
                from_=sender,
                to=verified_number
            )
        print(message.status)

#Example output
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

