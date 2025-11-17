🕹️ Flask Arcade: Project Submission

This repository contains the source code for the Flask Mini-Game Arcade, a simple web application designed to host classic, browser-based games. This project serves as a demonstration of server-side web development using the Flask framework, session management, and external API integration.

✨ Features

Mini-Game Hosting: Includes fully functional implementations of two classic games: Rock Paper Scissors (RPS) and Connect Four.

Session Management: Uses Flask sessions to maintain player scores (RPS) and game state (Connect Four) across requests.

External API Integration: Displays real-time weather data on the main lobby page by integrating with the OpenWeatherMap API. (Weather is currently hardcoded for Noida, India.)

Production Readiness: Configured for easy deployment using gunicorn and a standard requirements.txt.

⚙️ Project Structure

.
├── app.py                # The main Flask application file (routes, logic, API integration)
├── Procfile              # Configuration file for production deployment (starts gunicorn)
├── requirements.txt      # List of necessary Python libraries (Flask, requests, gunicorn)
├── README.md             # This document
├── static/
│   └── style.css         # Custom CSS for application styling and layout
└── templates/
    ├── lobby.html        # Main arcade lobby and weather display
    ├── index.html        # Rock Paper Scissors game interface
    └── connect4.html     # Connect Four game interface



🚀 Getting Started

These instructions will get a copy of the project up and running on your local machine for development and testing purposes.

Prerequisites

You need Python 3.13 installed on your system.

Installation

Clone the Repository:

git clone [YOUR_REPOSITORY_URL_HERE]
cd flask_arcade


Create a Virtual Environment:

python -m venv venv
source venv/bin/activate  # On Linux/macOS
# .\venv\Scripts\activate # On Windows


Install Dependencies:
Install all required Python packages from the requirements.txt file.

Use this command in terminal " pip install -r requirements.txt "


Running the Application

Start the Flask application using the development server:

python app.py


The application will be available at http://127.0.0.1:5000/.

🌐 Deployment 

This application is ready to be deployed to any Python-friendly PaaS like Render, Railway, or Heroku.

The following files ensure a smooth deployment process:

requirements.txt: Specifies the Flask, requests, and gunicorn packages.

Procfile: Contains the startup command for the web server: web: gunicorn app:app

🔑 API Key Note
The OpenWeatherMap API key used for the weather feature is stored directly in app.py for simplicity in this submission. For real-world production applications, this key should be stored securely as an Environment Variable.