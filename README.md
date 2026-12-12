# University Website & AI Chatbot

## 1. Project Overview

The University Website & AI Chatbot is a web-based project designed to provide users with easy access to university information and services.

The system combines a university website with an interactive chatbot interface that helps users explore university faculties, access available information, and ask university-related questions.

The project uses structured university data and contextual information to support the chatbot functionality.

**Note:** The website and its local backend are currently runnable. Integration with the final aggregation team's API is handled separately and is not yet completed.

## 2. Project Objectives

- Provide an organized platform for accessing university information.
- Present information about university faculties and available services.
- Develop an interactive chatbot interface.
- Improve the user experience through a simple and accessible interface.
- Provide suggested questions to help users navigate the website.

## 3. Main Features

- **University Information:** Display university-related content and information.
- **Faculties Information:** Provide details about university faculties.
- **Chatbot Interface:** Allow users to submit university-related questions.
- **Context Management:** Use available university data to support relevant responses.
- **Suggested Questions:** Help users explore common questions.
- **User Interface:** Provide a simple and user-friendly website.

## 4. Project Structure

The project is organized into the following files and directories:

### Main Project Files

- **app.py:** Main Flask application.
- **context.py:** Handles chatbot context and university data.
- **mock_endpoint.py:** Provides a mock API endpoint for testing.
- **requirements.txt:** Lists the required Python packages.
- **README.md:** Main project documentation.
- **DEPLOYMENT.md:** Contains setup and deployment instructions.
- **run.bat:** Automates the application startup process on Windows.
- **.gitignore:** Specifies files and directories ignored by Git.
- **content.md:** Contains university-related content.

### Data Directory (data/)

- **faculties.json:** Contains university faculties information.
- **suggestions.json:** Contains suggested questions and recommendations.

### Static Directory (static/)

- **style.css:** Contains website styling.

### Templates Directory (templates/)

- **index.html:** Contains the main website interface.

### Tests Directory (tests/)

- **test_cases.json:** Contains predefined test scenarios for chatbot behavior.

## 5. Technologies Used

### Backend
- Python
- Flask
- Requests

### Frontend
- HTML
- CSS
- JavaScript

### Data Storage
- JSON

### Development Tools
- Git
- GitHub
- Visual Studio Code

## 6. Installation & Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- Visual Studio Code (recommended).

### Clone the Repository

```bash
git clone https://github.com/yarahamdy1213/university_website.git
cd university_website
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Virtual Environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 7. Running the Project

### Option 1: Using the Startup Script (Windows)

Double-click the `run.bat` file.

The script automatically:

1. Checks Python availability.
2. Creates the virtual environment if it does not exist.
3. Installs the required dependencies.
4. Starts the Flask application.

### Option 2: Manual Execution

Activate the virtual environment and run:

```bash
python app.py
```

After starting the application, open the following address in your browser:

```text
http://127.0.0.1:5000
```

Keep the terminal window open while using the website.

## 8. Testing

The project includes predefined test scenarios in:

`tests/test_cases.json`

These scenarios cover different chatbot situations, such as:

- General university questions.
- Questions requiring faculty clarification.
- Questions about unpublished information.
- Questions about unavailable information.
- Connection errors and timeout scenarios.

The JSON file contains test cases and does not itself execute automated tests.

## 9. API Integration

The chatbot backend is intended to communicate with the aggregation team's API.

The final API integration and endpoint configuration are handled by the aggregation team.

Until the real endpoint is connected, chatbot responses may be provided through the current mock or demonstration behavior.

## 10. Team Collaboration

The project is developed collaboratively using Git and GitHub.

Each team member is responsible for a specific part of the project. Team members contribute to the shared repository, commit their changes, and push updates to keep the project organized and synchronized.

## 11. Project Status

**Development in Progress**

- Project structure and initial setup are prepared.
- The Flask application runs locally.
- The Windows startup script has been tested successfully.
- Required Python dependencies are documented.
- Final chatbot API integration is pending the aggregation team's work.
- Further testing and deployment activities are part of the remaining project work.