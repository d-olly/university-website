# Deployment & Setup Guide

## 1. Overview

This document explains how to set up and run the University Website & AI Chatbot project on a local Windows machine.

The project uses Python and Flask for the backend and provides a web-based university interface.

## 2. Prerequisites

Before running the project, make sure you have:

- Python 3.10 or later installed.
- Git installed.
- Visual Studio Code (recommended).

## 3. Clone the Repository

Open PowerShell or the VS Code terminal and run:

```bash
git clone https://github.com/yarahamdy1213/university_website.git
cd university_website
```

## 4. Create a Virtual Environment

Create an isolated Python environment:

```bash
python -m venv .venv
```

## 5. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents script execution, use Command Prompt and run:

```cmd
.venv\Scripts\activate.bat
```

## 6. Install Dependencies

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

## 7. Run the Application

### Option 1: Using run.bat

Double-click `run.bat` in the project folder.

The script automatically checks Python, creates the virtual environment if needed, installs dependencies, and starts the Flask application.

### Option 2: Manual Execution

Run:

```bash
python app.py
```

## 8. Access the Website

After the Flask server starts, open your browser and visit:

http://127.0.0.1:5000

Keep the terminal window open while using the application.

To stop the server, press:

```text
CTRL + C
```

## 9. Project Configuration and Notes

- The `.venv` directory contains the local virtual environment and should not be uploaded to GitHub.
- Dependencies are listed in `requirements.txt`.
- The chatbot's final connection to the aggregation team's API is handled separately.
- Until the real API endpoint is integrated, the chatbot may display mock or demonstration responses.
- The project currently runs locally and requires additional configuration for public hosting.

## 10. Troubleshooting

### Python is not recognized

Make sure Python is installed and added to the system PATH.

### Missing dependencies

Activate the virtual environment and run:

```bash
python -m pip install -r requirements.txt
```

### Port already in use

Make sure another application is not already using port 5000.

### Application does not start

Check the terminal for error messages and verify that the required project files are present.