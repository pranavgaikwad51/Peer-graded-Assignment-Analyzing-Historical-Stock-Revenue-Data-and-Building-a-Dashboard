# Import libraries
import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup
import plotly.graph_objects as go

# -----------------------------
# 1. Extract Tesla Stock Data
# -----------------------------
tsla = yf.Ticker("TSLA")
tesla_stock = tsla.history(period="max")
tesla_stock.reset_index(inplace=True)
tesla_stock = tesla_stock[["Date", "Close", "Open"]]
tesla_stock.head()  # Display first few rows

# -----------------------------
# 2. Extract Tesla Revenue Data
# -----------------------------
url_tsla = "https://www.macrotrends.net/stocks/charts/TSLA/tesla/revenue"
html_tsla = requests.get(url_tsla).text
soup_tsla = BeautifulSoup(html_tsla, "html.parser")

# Extract table
tsla_revenue = pd.DataFrame(columns=["Date", "Revenue"])
for table in soup_tsla.find_all("table"):
    if "Tesla Quarterly Revenue" in table.text:
        rows = table.find_all("tr")
        for row in rows[1:]:
            cols = row.find_all("td")
            if len(cols) == 2:
                date = cols[0].text.strip()
                revenue = cols[1].text.strip().replace("$","").replace(",","")
                tsla_revenue = tsla_revenue.append({"Date": date, "Revenue": revenue}, ignore_index=True)

tsla_revenue.dropna(inplace=True)
tsla_revenue.tail()  # Display last few rows

# -----------------------------
# 3. Extract GameStop Stock Data
# -----------------------------
gme = yf.Ticker("GME")
gme_stock = gme.history(period="max")
gme_stock.reset_index(inplace=True)
gme_stock = gme_stock[["Date", "Close", "Open"]]
gme_stock.head()

# -----------------------------
# 4. Extract GameStop Revenue Data
# -----------------------------
url_gme = "https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue"
html_gme = requests.get(url_gme).text
soup_gme = BeautifulSoup(html_gme, "html.parser")

gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])
for table in soup_gme.find_all("table"):
    if "GameStop Quarterly Revenue" in table.text:
        rows = table.find_all("tr")
        for row in rows[1:]:
            cols = row.find_all("td")
            if len(cols) == 2:
                date = cols[0].text.strip()
                revenue = cols[1].text.strip().replace("$","").replace(",","")
                gme_revenue = gme_revenue.append({"Date": date, "Revenue": revenue}, ignore_index=True)

gme_revenue.dropna(inplace=True)
gme_revenue.tail()

# -----------------------------
# 5. Tesla Stock and Revenue Dashboard
# -----------------------------
def make_dashboard(stock_data, revenue_data, company_name):
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=stock_data['Date'], y=stock_data['Close'],
        name="Stock Price"
    ))
    
    fig.add_trace(go.Bar(
        x=revenue_data['Date'], y=revenue_data['Revenue'],
        name="Revenue", yaxis="y2"
    ))
    
    fig.update_layout(
        title=f"{company_name} Stock Price and Revenue",
        xaxis_title="Date",
        yaxis_title="Stock Price",
        yaxis2=dict(title="Revenue", overlaying="y", side="right"),
        legend=dict(x=0.1, y=1.1, orientation="h")
    )
    
    fig.show()

make_dashboard(tesla_stock, tsla_revenue, "Tesla")

# -----------------------------
# 6. GameStop Stock and Revenue Dashboard
# -----------------------------
make_dashboard(gme_stock, gme_revenue, "GameStop")

# -----------------------------
# 7. Share Notebook
# -----------------------------
# Save your notebook: File -> Download as -> .ipynb
# Take screenshots of code + output for submission
