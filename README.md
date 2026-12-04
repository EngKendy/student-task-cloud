# Cloud-Based Student Task Manager

A lightweight web application built with **Python (Flask)** and **SQLite** for managing academic assignments, priorities, and deadlines. Developed for the **BIT2225 Cloud Computing** deployment project.

## Features
- **Task Management:** Create, toggle completion status, and delete academic tasks by unit code and priority.
- **Status Filtering:** Filter tasks by `All`, `Pending`, or `Completed`.
- **Live Metrics:** Automatically calculates total, pending, and completed tasks.
- **REST API Endpoint:** Exposes task data in JSON format at `/api/tasks`.

## Project Structure
```text
student-task-cloud/
├── app.py               # Flask backend and SQLite database logic
├── requirements.txt     # Python dependencies (Flask, Gunicorn)
├── templates/
│   └── index.html         # Bootstrap 5 frontend interface
├── .gitignore           # Ignored files for version control
└── README.md            # Project documentation