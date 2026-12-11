# CodeAlpha Task 3 — Project Management Tool

A simple Django task board. Create tasks, assign a name, and move each task through To do → In progress → Done. Admin management is available at `/admin/`.

## Run on macOS
`python3 -m venv venv`
`source venv/bin/activate`
`pip install -r requirements.txt`
`python3 manage.py makemigrations board`
`python3 manage.py migrate`
`python3 manage.py runserver`
Open http://127.0.0.1:8000

## GitHub
`git init`
`git add .`
`git commit -m "Initial project"`
`git branch -M main`
`git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git`
`git push -u origin main`

Create the empty GitHub repository first and replace the URL above.
