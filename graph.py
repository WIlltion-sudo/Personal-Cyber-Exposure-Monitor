import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv(
    "history.csv"
)

plt.plot(
    data["score"]
)

plt.title(
    "Cyber Exposure Trend"
)

plt.show()
