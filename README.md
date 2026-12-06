# ⚡ Productivity Management System

### 🚀 Organize Your Tasks. Track Your Progress. Boost Your Productivity.

A Python-based **Productivity Management System** that helps users organize daily tasks, manage priorities, monitor deadlines, and analyze productivity through interactive data visualizations.

<p align="center">

  ![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
  ![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
  ![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
  ![Status](https://img.shields.io/badge/Project-Completed-success)

</p>

---

## 📌 About The Project

The Productivity Management System is designed to make everyday task management simple and efficient.

Users can create, view, update, delete, and search tasks. The application stores task information in a CSV file and uses **Pandas** to generate productivity reports. **Matplotlib** creates visual charts to help users understand their task completion, categories, and priorities.

### 🎯 Project Objectives

- Build a practical Python application.
- Understand file handling using CSV.
- Apply data analysis using Pandas.
- Create data visualizations using Matplotlib.
- Improve task organization and productivity tracking.

---

## ✨ Features

| Feature | Description |
|---|---|
| ➕ Add Tasks | Create tasks with descriptions and due dates |
| 📋 View Tasks | Display all saved tasks |
| ✏️ Update Tasks | Modify task information |
| 🗑️ Delete Tasks | Remove unwanted tasks |
| 🔍 Search Tasks | Find tasks using search |
| 📊 Productivity Report | Analyze task completion and productivity |
| 📈 Generate Charts | Visualize task statistics |
| 💾 CSV Storage | Save task records permanently |
| 🛡️ Input Validation | Validate priority, status, and due dates |

### 📝 Task Information

Each task contains:

- Task ID
- Task Name
- Description
- Category
- Priority: High, Medium, Low
- Due Date
- Status: Pending, In Progress, Completed

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data analysis and reports |
| Matplotlib | Data visualization |
| CSV | Task data storage |
| VS Code | Development environment |

---

## 📊 Data Visualizations

The application generates three productivity charts.

### 1. Task Completion Analysis

Shows the distribution of completed, pending, and in-progress tasks.

![Task Completion Chart](charts/completion_chart.png)

### 2. Category-wise Task Analysis

Displays how tasks are distributed across different categories.

![Category Chart](charts/category_chart.png)

### 3. Priority-wise Task Analysis

Shows the distribution of High, Medium, and Low priority tasks.

![Priority Chart](charts/priority_chart.png)

---

## 📸 Project Screenshots

### Main Menu

![Main Menu](screenshots/01_main_menu.png)

### Add New Task

![Add Task](screenshots/02_add_task.png)

### View All Tasks

![View Tasks](screenshots/03_view_tasks.png)

### Productivity Report

![Productivity Report](screenshots/04_productivity_report.png)

### Generated Charts

![Completion Chart](screenshots/05_completion_chart.png)

![Category Chart](screenshots/06_category_chart.png)

![Priority Chart](screenshots/07_priority_chart.png)

---

## 📁 Project Structure

```text
Productivity-Management-System/
│
├── main.py
├── task_manager.py
├── analysis.py
├── charts.py
├── tasks.csv
├── requirements.txt
├── README.md
│
├── charts/
│   ├── completion_chart.png
│   ├── category_chart.png
│   └── priority_chart.png
│
└── screenshots/
    ├── 01_main_menu.png
    ├── 02_add_task.png
    ├── 03_view_tasks.png
    ├── 04_productivity_report.png
    ├── 05_completion_chart.png
    ├── 06_category_chart.png
    └── 07_priority_chart.png
```

---

## ⚙️ Installation & Setup

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

### Step 2: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 3: Open the Project Folder

```bash
cd Productivity-Management-System
```

### Step 4: Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python main.py
```

---

## 🖥️ Application Menu

```text
========================================
     PRODUCTIVITY MANAGEMENT SYSTEM
========================================
1. Add New Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Search Task
6. Productivity Report
7. Generate Charts
8. Exit
========================================
Enter your choice:
```

---

## 📈 Productivity Analysis

The application calculates:

- Total number of tasks
- Completed tasks
- Pending tasks
- In-progress tasks
- Task completion percentage
- Category-wise task distribution
- Priority-wise task distribution

**Completion Rate Formula:**

```text
Completion Rate =
(Completed Tasks / Total Tasks) × 100
```

---

## 🧪 Testing

The application can be tested using these operations:

- Add a new task.
- View saved tasks.
- Update an existing task.
- Delete a task.
- Search for a task.
- Generate productivity reports.
- Generate all three charts.
- Try invalid priority, status, and date inputs.

---

## 🔮 Future Improvements

Possible future enhancements:

- Graphical User Interface (GUI)
- SQLite database integration
- User login and authentication
- Email and deadline reminders
- Calendar integration
- Weekly and monthly productivity reports
- Web-based dashboard

---

## 🎓 Learning Outcomes

Through this project, I practiced:

- Python functions and modular programming
- Conditional statements and loops
- CSV file handling
- Exception handling and input validation
- Data analysis using Pandas
- Data visualization using Matplotlib
- Building a complete Python project

---

## 👨‍💻 Developer

**Dipanshu Kumar**

🎓 BCA – Artificial Intelligence & Data Science

🏫 K.R. Mangalam University

💻 Interests: Python, Data Analytics, Data Engineering, and Technology

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

---

<p align="center">

### ⚡ Built with Python. Powered by Productivity.

**Thank You for Visiting!**

</p>