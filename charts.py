import pandas as pd
import matplotlib.pyplot as plt
import os


def generate_charts():

    if not os.path.exists("tasks.csv"):
        print("No task records found!")
        return

    df = pd.read_csv("tasks.csv")

    if df.empty:
        print("No tasks available!")
        return

    os.makedirs("charts", exist_ok=True)

    # Completed vs Pending Chart
    completed = len(df[df["status"] == "Completed"])
    pending = len(df[df["status"] == "Pending"])
    progress = len(df[df["status"] == "In Progress"])

    plt.figure(figsize=(7, 5))
    plt.pie(
        [completed, pending, progress],
        labels=["Completed", "Pending", "In Progress"],
        autopct="%1.1f%%"
    )
    plt.title("Task Completion Analysis")
    plt.savefig("charts/completion_chart.png")
    plt.show()
    plt.close()

    # Category Chart
    plt.figure(figsize=(7, 5))
    df["category"].value_counts().plot(kind="bar")
    plt.title("Category-wise Tasks")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.tight_layout()
    plt.savefig("charts/category_chart.png")
    plt.show()
    plt.close()

    # Priority Chart
    plt.figure(figsize=(7, 5))
    df["priority"].value_counts().reindex(
        ["High", "Medium", "Low"], fill_value=0
    ).plot(kind="bar")
    plt.title("Priority-wise Tasks")
    plt.xlabel("Priority")
    plt.ylabel("Number of Tasks")
    plt.tight_layout()
    plt.savefig("charts/priority_chart.png")
    plt.show()
    plt.close()

    print("All charts generated successfully!")