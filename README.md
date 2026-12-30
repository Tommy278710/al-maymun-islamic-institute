# Al-Maymun Islamic Institute Website

A Flask website developed for Al-Maymun Islamic Institute. The interface uses an emerald green and gold colour scheme and includes Arabic and English navigation.

## Homepage Preview

![Al-Maymun Islamic Institute homepage](images/home-page.png)

## Website Sections

- Home
- About the Institute
- Programmes
- Library
- Publications
- Admissions
- Contact
- Student and staff portal areas

## Technology

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- SQLite by default
- HTML and CSS

## Local Configuration

Use Python 3.11 or a compatible supported version.

Create a virtual environment and install the dependencies:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

On macOS or Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and replace the sample secret key. The application loads these settings when it starts.

Create the database tables:

```bash
flask --app app init-db
```

Start the development server:

```bash
flask --app app run
```

## Current Repository Limitation

The Python routes refer to a number of Jinja templates under a `templates` directory. The current repository does not contain the complete set of referenced templates. The source layout must be completed before a fresh installation can reproduce every page shown in the screenshots.

The screenshots are interface references, not proof that the current repository can be deployed from a clean checkout.

## Security

Set a private, randomly generated `SECRET_KEY`. Keep `.env`, the SQLite database and uploaded documents out of version control. Administrative, lecturer and student routes check the signed-in user's assigned role.

## Repository

[View source code](https://github.com/Tommy278710/al-maymun-islamic-institute)
