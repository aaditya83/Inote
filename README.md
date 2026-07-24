# iNote

A lightweight FastAPI note-taking application that stores notes in MongoDB and renders the note list through a simple HTML template.

## Features

- Create notes with a title, content, and important flag
- Display all notes in the browser
- FastAPI backend with MongoDB persistence
- Static files and Jinja templates support

## Tech Stack

- Python
- FastAPI
- MongoDB with PyMongo
- Jinja2 templates

## Project Structure

- `main.py` — application entry point and router registration
- `routes/notes.py` — API routes for listing and adding notes
- `models/note.py` — Pydantic note model
- `schema/note.py` — response conversion helpers
- `config/db.py` — MongoDB connection setup
- `templates/` — HTML templates
- `static/` — static assets

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install fastapi uvicorn pymongo jinja2 python-multipart
```

3. Ensure MongoDB connectivity is available. The app currently uses a MongoDB Atlas connection string in `config/db.py`.

## Run the App

```bash
uvicorn main:app --reload
```

Then open:

```text
http://127.0.0.1:8000/
```

## API Endpoints

- `GET /` — renders the notes page
- `POST /` — creates a new note from form data

## Commit Message

```text
Add initial FastAPI note app with MongoDB-backed note CRUD UI
```
