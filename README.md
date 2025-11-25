# Chemical Equipment Parameter Visualizer

A hybrid application for visualizing chemical equipment parameters with a shared Django backend, React web frontend, and PyQt5 desktop client.

## Screenshots

### React Web Application
![Web App](screenshots/web-dashboard.png)

### PyQt5 Desktop Application
![Desktop App](screenshots/desktop-main.png)

---

## Introduction

This project was built for the **Hybrid Web + Desktop Application** internship screening task. The application allows users to upload CSV files containing chemical equipment data (equipment name, type, flowrate, pressure, temperature) and visualize the data through interactive charts and statistics.

The system uses a dual-frontend architecture where a single Django REST API backend serves both a React web interface and a native PyQt5 desktop application. Users can access the same functionality through either interface - the web version for browser-based access, or the desktop version for offline use and native OS integration.

While both frontends look similar for consistency, they use completely different rendering approaches. The web version uses Chart.js for visualizations in the browser, while the desktop version uses Matplotlib charts embedded in native Qt widgets - no browser engine involved.

---

## Features

### Core Functionality
- **CSV Upload & Parsing** — File picker to upload equipment data
- **Dynamic Visualization** — Interactive charts (Chart.js on web, Matplotlib on desktop)
- **Historical Data Tracking** — SQLite database stores the last 5 uploads with metadata
- **PDF Report Generation** — Export summary statistics and full equipment tables
- **User Authentication** — Token-based auth using Django's built-in User model for secure access to both frontends

### Technical Highlights
- **Shared Django Backend** serving RESTful endpoints to both clients
- **Real-time Statistics** — Total count, averages (flowrate/pressure/temperature), and equipment type distribution


## Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | Django 5.2 + Django REST Framework | API server & business logic |
| **Web Frontend** | React.js + Vite + Chart.js | Browser-based visualization |
| **Desktop Frontend** | PyQt5 + Matplotlib | Native desktop application |
| **Data Processing** | Pandas | CSV parsing & statistical analysis |
| **Database** | SQLite | Data persistence & upload history |
| **Reports** | ReportLab | PDF generation |
| **API Auth** | Django Token Authentication | Secure endpoint access |

---

## Getting Started

### Prerequisites
- Python 3.10+ (for Django backend & desktop app)
- Node.js 18+ & npm (for React web frontend)

###  Backend Setup

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations and create database
python manage.py migrate

# Create a user account for authentication (follow prompts)
python manage.py createsuperuser

# Start Django development server
python manage.py runserver
```

The API will be available at `http://localhost:8000`

###  Web Frontend Setup

```bash
cd web-frontend

# Install dependencies
npm install

# Start Vite dev server
npm run dev
```

The web app will be available at `http://localhost:5173`

###  Desktop Frontend Setup

```bash
cd desktop-frontend

# Install dependencies (use the same venv as backend, or create a new one)
pip install -r requirements.txt

# Launch the PyQt5 application
python main.py
```

---

## Configuration

### CORS Settings
If your web dev server runs on a port other than `5173`, update:
- `backend/config/settings.py` → `CORS_ALLOWED_ORIGINS` list

### API Base URL
If the Django server runs on a different port, update:
- `web-frontend/src/config.js` → `API_BASE_URL` constant
- `desktop-frontend/api.py` → `BASE_URL` constant

---

## CSV Format

The CSV file should follow this structure:

```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Reactor A,Reactor,150.5,10.2,85.0
Heat Exchanger B,Heat Exchanger,200.3,15.5,120.0
Pump C,Pump,100.0,5.0,40.0
```

**Required columns:**
- `Equipment Name` (string)
- `Type` (string, e.g., Reactor, Pump, Heat Exchanger)
- `Flowrate` (numeric)
- `Pressure` (numeric)
- `Temperature` (numeric)

---

## Submission

This project was created as a submission for the **Hybrid Web + Desktop Application** internship screening task. It demonstrates full-stack development across web and desktop platforms with a shared backend API, focusing on data visualization, user authentication, and clean architecture.

