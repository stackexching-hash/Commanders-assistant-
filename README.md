Python Flask Server

A Python application running with Flask and an isolated Virtual Environment (VENV). Compatible with Windows 10 and Windows 11.

Features

- Python Virtual Environment
- Flask Web Server
- Dependency Management
- Localhost Support
- Easy Installation
- Windows Compatibility

Requirements

- Windows 10 / Windows 11
- Python 3.10 or newer
- pip
- Git (optional)

Project Structure

project/
├── .venv/
├── app.py
├── requirements.txt
├── README.md
├── templates/
├── static/
└── .env

Installation

1. Clone Repository

git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER

2. Create Virtual Environment

py -m venv .venv

3. Activate Virtual Environment

.venv\Scripts\activate

4. Upgrade pip

py -m pip install --upgrade pip

5. Install Dependencies

py -m pip install -r requirements.txt

6. Run Application

py app.py

Access Server

Open your browser:

http://127.0.0.1:5000

Deactivate Virtual Environment

deactivate

Troubleshooting

If Python is not recognized:

py --version

If dependencies are missing:

py -m pip install -r requirements.txt

If the virtual environment does not activate, use:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1

Security

- Never upload ".env" or secret API keys.
- Keep ".venv/" out of Git.
- Use strong admin passwords.
- Do not expose Flask development server publicly.

License

Specify your preferred license before publishing.

---

Status: Initial Setup
Platform: Windows 10 / Windows 11
Backend: Python + Flask
Environment: VENV
Server: Localhost
