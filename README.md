# Sticky Notes App

This is a simple Django app where you can create, view, edit, and delete notes.  
It shows the basics of Django: models, views, templates, and CRUD functionality.

---

## How to set it up (Windows)

1. Get the code 
   Download or clone the project into a folder on your computer.

2. Make a virtual environment  
   Open Command Prompt or PowerShell in the project folder and run:
   ```bash
   python -m venv venv
   ```
   Then activate it:
   ```bash
   venv\Scripts\activate
   ```

   > Don’t send your `venv` folder with the project. Everyone creates their own.

3. Install the requirements  
   ```bash
   pip install -r requirements.txt
   ```

4. Set up the database 
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. Run the server  
   ```bash
   python manage.py runserver
   ```
   Then open your browser at:  
   `http://127.0.0.1:8000`

---

## Project layout

- `manage.py` → Django’s command-line utility  
- `requirements.txt` → List of dependencies  
- `README.md` → Setup instructions  
- `bulletin_board/` → Project settings (settings.py, urls.py, etc.)  
- `posts/` → Sticky Notes app  
  - `models.py` → Post & Author models  
  - `views.py` → CRUD views  
  - `forms.py` → PostForm  
  - `urls.py` → App URLs  
  - `templates/` → HTML templates  
    - `base.html`  
    - `post_list.html`  
    - `post_detail.html`  
    - `post_form.html`  
    - `notes_confirm_delete.html`

---

## Features

- Add new notes  
- See all notes or one note in detail  
- Edit notes  
- Delete notes (with confirmation)

---

## Notes

- All functions and classes have docstrings.  
- The app uses Django’s standard CRUD flow.  
- The `venv` folder is not included — just use `requirements.txt` to install dependencies.
```

---