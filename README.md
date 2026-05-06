# Task Management System

A simple Django todo/task management web app built with Python and Django.

## Project structure

- `manage.py` — Django management script
- `todo/` — app containing models, views, templates, urls
- `todoproject/` — project settings, URL configuration, WSGI/ASGI
- `db.sqlite3` — local SQLite database (not recommended for production)

## Features

- Add new tasks
- Edit existing tasks
- Delete tasks
- Confirm delete via template

## Run locally

1. Create a Python virtual environment:

```bash
python -m venv venv
```

2. Activate the environment:

```powershell
venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install django
```

4. Run migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

6. Open the app in your browser:

```
http://127.0.0.1:8000/
```

## Notes

- This repo is currently uploaded to GitHub at `https://github.com/Satyam-Katiyar571499/task-management-system`.
- For a live deployment, use a Django-capable host such as Render, Railway, or Heroku.
- This project now includes `requirements.txt`, `Procfile`, and `runtime.txt` for deployment support.

## Deploy on Vercel

Vercel is not optimized for Django apps, but you can still try it with a custom deployment configuration. If Vercel does not work, use Render or Railway instead.

### Recommended Vercel settings

- Framework Preset: `Other`
- Install Command: `pip install -r requirements.txt`
- Build Command: `python manage.py migrate`
- Output Directory: leave blank

> If Vercel fails, deploy on Render or Railway using the same repo and `Procfile`.

## Add to GitHub

If you make any changes, commit them and push with:

```bash
git add .
git commit -m "Add README"
git push
```
