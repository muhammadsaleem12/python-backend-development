# Python Environment & FastAPI Setup

## 1. Prerequisites

Before starting FastAPI development, we need:

- Python installed on the system.
- Visual Studio Code (VS Code) as the code editor.
- Python extension for VS Code.
- A terminal (PowerShell or Command Prompt on Windows).
- pip, Python's package installer.

### Verify Python Installation

Open the terminal and run:

```bash
python --version
```

This checks whether Python is installed and accessible through the terminal.

To check pip:

```bash
python -m pip --version
```

If both commands return version information, the basic Python environment is ready.

## 2. What Is a Virtual Environment?

A virtual environment is an isolated Python environment created specifically for a project.

It allows each project to have its own installed packages and dependencies without interfering with other Python projects or the system-wide Python installation.

### Why Use Virtual Environments?

Imagine working on two different projects:

- Project A requires FastAPI version X.
- Project B requires a different version of FastAPI.

Installing everything globally can cause dependency conflicts.

Virtual environments solve this by keeping project dependencies separate.

**Best practice:** Create a separate virtual environment for every Python project.

## 3. Creating a Virtual Environment (Windows)

First, navigate to the project directory:

```powershell
cd path\to\project
```

Create a virtual environment:

```powershell
python -m venv venv
```

Here:

- `python` runs the Python interpreter.
- `-m venv` executes Python's built-in virtual environment module.
- The final `venv` is the name of the environment directory.

### Activate the Environment

For PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Command Prompt:

```cmd
venv\Scripts\activate.bat
```

Once activated, the terminal should display something similar to:

```text
(venv) PS C:\path\to\project>
```

The `(venv)` prefix indicates that the virtual environment is active.

### If PowerShell Blocks Activation

Windows may block activation scripts due to its execution policy.

One option is to activate using Command Prompt instead.

Alternatively, use a temporary PowerShell execution policy for the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

## 4. Creating a Virtual Environment (macOS)

Navigate to the project directory:

```bash
cd path/to/project
```

Create the environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

The terminal should now display `(venv)` before the prompt.

## 5. Installing FastAPI

Make sure the virtual environment is activated.

Install FastAPI and Uvicorn:

```bash
python -m pip install "fastapi[all]"
```

This installs FastAPI and its all dependencies, including the development server tooling.

## 6. Starting a FastAPI Application

Create a Python file named:

```text
main.py
```

Add a basic FastAPI application:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello World"}
```

This creates a basic API with one GET endpoint.

### Run the Development Server

From the project directory, run:

```bash
fastapi dev course-project/main.py
```

FastAPI's development server will start locally.

Alternatively, using Uvicorn directly:

```bash
uvicorn main:app --reload
```

Here:

- `uvicorn` starts the ASGI server.
- `main` refers to the Python file `main.py`.
- `app` refers to the FastAPI instance named `app`.
- `--reload` automatically restarts the server when code changes are detected.

The application should be accessible at:

```text
http://127.0.0.1:8000
```

## 7. Automatic API Documentation

FastAPI automatically generates interactive API documentation.

After starting the application, visit:

**Swagger UI:**

```text
http://127.0.0.1:8000/docs
```

**ReDoc:**

```text
http://127.0.0.1:8000/redoc
```

These interfaces allow developers to explore API endpoints, inspect request and response schemas, and try API requests.

## 8. Deactivating the Virtual Environment

When finished working, run:

```bash
deactivate
```

This exits the virtual environment and returns the terminal to the system's normal Python environment.

## 9. Managing Dependencies

To save installed dependencies:

```bash
python -m pip freeze > requirements.txt
```

To install dependencies from an existing requirements file:

```bash
python -m pip install -r requirements.txt
```

This helps recreate the project's Python environment on another machine.

## 10. Important Notes

- Always activate the project's virtual environment before installing dependencies.
- Never commit the virtual environment directory to GitHub.
- Keep secrets and environment variables out of version control.
- Use `requirements.txt` to document project dependencies.
- Use the correct Python interpreter in VS Code.
- The virtual environment is local to the project and can be recreated when needed.

---

**Setup complete:** A Python project with an isolated environment and FastAPI installed is ready for development.
