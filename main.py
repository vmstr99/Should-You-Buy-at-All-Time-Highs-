# %%
import pandas as pd
import numpy as np
import yfinance as yf
from utils.utils import plot_time_series

# %%
# ## Download S&P 500 Data
# Download historical S&P 500 data from 1950 onwards
sp500 = yf.download("^GSPC", start="1950-01-01")
sp500.columns = sp500.columns.get_level_values(0)
print(sp500.shape)
plot_time_series(
    sp500.index,
    sp500["Close"],
    label="GSPC Close",
    title="S&P500 closing",
)
# %%
# **Hypothesis**: "If you randomly picked a trading day for the Dow Jones Industrial Average between 1930-2020, there is over a 95% chance that the Dow would close lower on some day in the future."
#
# In order to verify this I will get the data for DJI (strating from 1992 instead of 1930)
djia = yf.download("^DJI", start="1930-01-01", end="2020-12-31", interval="1d")
djia.columns = djia.columns.get_level_values(0)
print(djia.shape)
# %%
plot_time_series(
    djia.index,
    djia["Close"],
    label="DJIA Close",
    title="Dow Jones Industrial Average Closing Prices (1930-2020)",
)
# %%
days_exceeded = 0
total_days = len(djia)

for i in range(total_days - 1):
    current_price = djia.Close.iloc[i]
    future_prices = djia.Close.iloc[i + 1 :]

    if (future_prices > current_price).any():
        days_exceeded += 1


probability = days_exceeded / total_days
print(f"Probability that a randomly picked day is eventually exceeded: {probability}")

# In my case this assumption is equal to 99.98%.
# In this case it means that we are at an all time high.
# %%
djia_last_15_entries = djia.tail(15)
plot_time_series(
    djia_last_15_entries.index,
    djia_last_15_entries["Close"],
    label="DJIA Close",
    title="Dow Jones Industrial Average Closing Prices last 15 days",
)
max_price = djia["Close"].max()
print("Maximum closing price:", max_price)
max_date = djia["Close"].idxmax()
print("Date of maximum closing price:", max_date)
# %%
