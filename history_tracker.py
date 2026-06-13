import csv

from datetime import datetime

def save_history(score):

    with open(
        "history.csv",
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now(),
            score
        ])
