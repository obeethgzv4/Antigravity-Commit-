# Google Cloud Day 2026 - Conference Website

A simple, responsive 1-day conference website built with Flask, HTML, CSS, and JavaScript.

## Features
- **Schedule View**: View the 8 scheduled talks, including time, title, description, and speakers.
- **Search**: Filter talks by title, speaker name, or category directly on the client side.
- **Responsive Design**: Works on desktop and mobile.
- **Speaker Info**: display speaker details and LinkedIn links.

## Tech Stack
- **Backend**: Python (Flask)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)

## Setup & Installation

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Create a virtual environment** (optional but recommended):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install flask
    ```

4.  **Run the application**:
    ```bash
    python app.py
    ```

5.  **Open in Browser**:
    Visit `http://127.0.0.1:5000`

## Customization

- **Data**: Modify the `SPEAKERS` and `TALKS` lists in `app.py` to change the content.
- **Styles**: Edit `static/style.css` to change colors and layout.
- **Logic**: Edit `static/script.js` to modify search behavior.
