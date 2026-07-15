# 📈 Stock News Alert

A Python application that monitors daily stock price changes and sends SMS alerts with relevant news articles when a stock's price changes by more than a specified percentage.

This project uses the Alpha Vantage API to retrieve stock market data, NewsAPI to gather recent news articles, and Twilio to send SMS notifications.

---

## Features

- Retrieves daily stock prices from Alpha Vantage
- Calculates daily percentage change
- Fetches the top three news articles related to the company
- Sends SMS notifications using Twilio when the price movement exceeds a configurable threshold
- Stores API keys securely using environment variables

---

## Technologies Used

- Python
- Requests
- Twilio
- python-dotenv
- Alpha Vantage API
- NewsAPI

---

## Example Notification
TSLA: 🔺5.38%

Headline:
Tesla shares jump after quarterly earnings.

Brief:
Tesla exceeded analyst expectations, driving strong gains in the stock price.
---

## Setup

1. Clone this repository.

2. Install the required packages:

3. Create a `.env` file using the provided `.env.example`.

4. Add your API keys and Twilio credentials.

5. Run the program:
