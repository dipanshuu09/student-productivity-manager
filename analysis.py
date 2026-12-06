import pandas as pd
import os

def productivity_report():

    if not os.path.exists("tasks.csv"):
        print("No task records found!")
        return

    df = pd.read_csv("tasks.csv")

    if df.empty:
        print("No tasks available!")
        return

    total = len(df)

    completed = len(df[df["status"] == "Completed"])
    pending = len(df[df["status"] == "Pending"])
    progress = len(df[df["status"] == "In Progress"])

    percentage = (completed / total) * 100

    print("\n======= PRODUCTIVITY REPORT =======")

    print("Total Tasks:", total)
    print("Completed Tasks:", completed)
    print("Pending Tasks:", pending)
    print("In Progress:", progress)

    print("Completion Rate:", round(percentage, 2), "%")

    print("\nCategory-wise Tasks:")
    print(df["category"].value_counts())

    print("\nPriority-wise Tasks:")
    print(df["priority"].value_counts())

    print("===================================")