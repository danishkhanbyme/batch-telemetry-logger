# Batch Telemetry Logger

A real-time industrial telemetry & fault monitoring dashboard built with **Flask**, **SQLite**, and **Vanilla JavaScript**.

## Features

- **Live Telemetry Feed:** Auto-refreshes every 2 seconds from `/api/logs`
- **4-Panel KPI Dashboard:** Total Logs, Running, Total Faults, Active (Unacked)
- **Filtering & Live Search:** Filter by status (`All Status`, `RUNNING`, `FAULT`, `Unacked Faults`) and search by line ID or fault code
- **Fault Acknowledgement with Safety:** Row-level `Ack` and one-click `Ack All` (`/api/ack_all`) with confirmation dialog and automatic disabled state when active faults are 0
- **Live Beep Alerts:** Audio notification for new unacked faults with a `Sound: ON/OFF` toggle
- **Empty-State UI:** Clean `No matching records found.` message when a filter or search returns zero rows
- **CSV Export:** Download telemetry logs directly from `/export.csv`

## Project Structure

- `app.py` – Flask backend, API endpoints, and SQLite database handling
- `simulator.py` – Python PLC data simulator for live testing
- `check_db.py` – Quick database inspection utility
- `logs.db` – SQLite database storing batch logs
- `templates/index.html` – Frontend dashboard UI

## How to Run

1. Start the Flask server:
   ```powershell
   python app.py
   ```
2. (Optional) Start the simulated PLC data generator in a second terminal:
   ```powershell
   python simulator.py
   ```
3. Open `http://127.0.0.1:5000` in your browser.
4.<img width="1352" height="681" alt="Screenshot 2026-12-25 213835" src="https://github.com/user-attachments/assets/69f7143a-c8c8-4efa-b20d-0d1090e758f8" />
5.<img width="1867" height="843" alt="image" src="https://github.com/user-attachments/assets/dff2551e-c925-4151-bdf6-2a39cadef826" />

