# User CRUD API

A robust REST API for user management, built with **FastAPI**. It includes a responsive web frontend for easy interaction.

## Features

-   **User Management**: Create, Read, Update, and Delete (CRUD) users.
-   **Search**: Filter users by Name, Email, or Age.
-   **Validation**:
    -   Email format validation.
    -   Age restriction (10 - 99 years).
-   **Frontend**: Built-in HTML/JS interface for managing users.
-   **Storage**: In-memory storage (hashmap) for fast operations.

## Tech Stack

-   **Backend**: Python, FastAPI, Pydantic
-   **Frontend**: HTML5, CSS3, Vanilla JavaScript
-   **Testing**: Pytest

## Setup & Running

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Start the Server**:
    ```bash
    python main.py
    ```
    or
    ```bash
    uvicorn main:app --reload
    ```

3.  **Access the Application**:
    -   **Frontend**: Open `http://127.0.0.1:8000/` in your browser.
    -   **API Documentation**: Visit `http://127.0.0.1:8000/docs`.

## how to Upload to GitHub

1.  **Initialize Git**:
    ```bash
    git init
    ```

2.  **Create `.gitignore`** (to ignore unnecessary files):
    Create a file named `.gitignore` and add:
    ```
    __pycache__/
    *.pyc
    .pytest_cache/
    venv/
    .env
    ```

3.  **Add Files**:
    ```bash
    git add .
    ```

4.  **Commit Changes**:
    ```bash
    git commit -m "Initial commit: User CRUD API with Frontend"
    ```

5.  **Create a Repository on GitHub**:
    -   Go to [GitHub.com](https://github.com/new).
    -   Create a new repository (e.g., `user-crud-api`).
    -   Do *not* initialize with README, .gitignore, or license (you already have them).

6.  **Connect and Push**:
    Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual details:
    ```bash
    git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
    git branch -M main
    git push -u origin main
    ```
