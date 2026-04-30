# Digital Library Management System

A modern, Python-based web application designed to demonstrate the transition from basic scripting to Full-Stack Development. This project showcases how to connect a Python backend (Flask) to a persistent JSON database and a responsive user interface (Tailwind CSS).

---

## Project Architecture

The system is built using a Client-Server Model:
- Client (Frontend): A web browser displaying HTML/Tailwind CSS.
- Server (Backend): Flask handles the logic, routing, and data processing.
- Database (Storage): A JSON file that stores book records persistently.

---

## Key Features

- Dynamic Web Dashboard: A clean, card-based UI to view the entire library inventory.
- Real-Time Status Tracking: Visual indicators for book availability (🟢 Available / 🔴 Issued).

CRUD Operations:
- Create: Add new books via a web form.
- Read: View all stored books instantly.
- Update: Toggle the status between "Issued" and "Available" with one click.

Persistent Storage: Data is saved to library_data.json, meaning your data survives even if the server is turned off.

---  

## Project Structure

```
LibraryWeb/
├── app.py               # Flask Server (Routing & Logic)
├── library_data.json    # JSON Database (Storage)
└── templates/           # UI Folder
    └── index.html       # Web Interface (HTML + Tailwind)

```

--- 

## Installation & Setup

**1. Prerequisites**

Ensure you have Python 3.x installed. Check via terminal:

```bash
python --version
```

**2. Setup Files**

Organize your files exactly as shown in the Project Structure above

**3. Install Flask**

Open your terminal in the project folder and run:

```bash
pip install flask
```
**4. Initialize Data**

Make sure your library_data.json contains an empty list to prevent errors:

```bash
[]
```

---

## How to Run the App

1. Open your terminal in the LibraryWeb folder.
2. Start the Flask server:
```
bash
python app.py
```
3. The terminal will show: * Running on http://127.0.0.1:5000
4. Open your browser and visit: http://127.0.0.1:5000

---

## Learning Outcomes
This project covers essential software engineering concepts:
- Web Routing: Mapping URLs to Python functions.
- Template Rendering: Passing data from Python to HTML dynamically.
- State Management: Handling data changes (Issued vs Available) and saving them to a file.
- UI/UX Design: Creating a user-friendly experience using modern CSS frameworks.
