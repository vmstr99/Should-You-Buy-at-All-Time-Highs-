# %%
import pandas as pd
import numpy as np
import yfinance as yf
# %%
sp500 = yf.download("^GSPC", start="1950-01-01")
# %%