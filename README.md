# Bakery Management System 🥐

A **Python + MySQL** Bakery Management System originally built for my 12th-grade Computer Science project.

## Features
- Inventory management: add/update/delete items
- Sales recording and daily/overall summaries
- Simple role separation (Admin/Staff) – optional
- Console-based UI (Python), MySQL backend
- Safe parameterized SQL queries

## Tech Stack
- **Python 3.8+**
- **MySQL 8+**
- Libraries: `mysql-connector-python`, `tabulate`

## Quick Start
1. **Clone / Download** this repo.
2. Create a virtual environment (recommended):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate    # on Windows
   # source .venv/bin/activate  # on macOS/Linux
   ```
3. Install deps:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `config.example.json` to `config.json` and put your MySQL credentials.
5. Create the database & tables:
   ```bash
   mysql -u <user> -p < yourpassword  # or use MySQL Workbench GUI
   # then run the SQL in bakery.sql (Workbench: File > Open SQL Script > Execute)
   ```
6. Run the app:
   ```bash
   python main.py
   ```

## Database
- Default database name: `bakery_db`
- Tables: `items`, `sales`, `users` (optional)
- See `bakery.sql` for schema

## Project Structure
```
Bakery-Management-System/
├─ main.py
├─ db.py
├─ bakery.sql
├─ requirements.txt
├─ config.example.json    # copy to config.json and edit
├─ README.md
├─ .gitignore
└─ screenshots/
```

## Future Improvements
- Low-stock & expiry alerts
- Basic authentication + hashed passwords
- Export reports to CSV
- Optional GUI (Tkinter) or Web (Flask/Django)

## License
MIT (optional – change if needed)
