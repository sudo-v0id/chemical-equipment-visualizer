# Chemical Equipment Parameter Visualizer

A hybrid web and desktop application for visualizing chemical equipment data with Django backend, React frontend, and PyQt5 desktop client.

## Screenshots

![Web App](screenshots/web-dashboard.png)
![Desktop App](screenshots/desktop-main.png)

## Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend (Web) | React.js + Chart.js | Web-based visualization |
| Frontend (Desktop) | PyQt5 + Matplotlib | Desktop application |
| Backend | Django + Django REST Framework | API server |
| Data Handling | Pandas | CSV parsing & analytics |
| Database | SQLite | Data persistence |

## Features

- CSV file upload (Web & Desktop)
- Data summary API with total count, averages, and equipment type distribution
- Interactive visualizations with Chart.js (Web) and Matplotlib (Desktop)
- Upload history management (stores last 5 uploads)
- PDF report generation
- User authentication

## Setup

**Backend:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Web Frontend:**
```bash
cd web-frontend
npm install
npm run dev
```

**Desktop:**
```bash
cd desktop-frontend
pip install -r requirements.txt
python main.py
```

## Configuration

If the web dev server runs on a port other than 5173, update:
- `backend/config/settings.py` → `CORS_ALLOWED_ORIGINS`
- `web-frontend/src/config.js` → API base URL

## CSV Format

```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Reactor A,Reactor,150.5,10.2,85.0
```

---

*Created for the Hybrid Web + Desktop Application internship screening task*
