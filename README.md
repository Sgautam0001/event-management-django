A Django-based Event Management System with separate user/admin flows to manage events and ground bookings.



https://github.com/user-attachments/assets/ccd44729-9481-47f2-a878-1fb7691ba0cb



## Features
- User registration page (landing)
- User login & logout
- View events
- Ground booking (user)
- Admin login & logout
- Admin dashboard: manage bookings
- Admin event management: add/update/delete events
- SQLite database for local development

## Tech Stack
- Python 3.x
- Django 3.2
- SQLite (default)
- HTML/CSS (templates) + static assets

## Project Structure
- `SCM/` — Django project settings & root URLs
- `scmapp/` — Main application (views, urls, models)
- `templates/` — HTML templates
- `static/` — CSS/JS/images
- `db.sqlite3` — Local SQLite database

## Setup (Local)
### 1) Clone
```bash
git clone https://github.com/Sgautam0001/event-management-django.git
cd event-management-django
