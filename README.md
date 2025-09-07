# Hudl Playwright Tests

Automated tests for Hudl login functionality using **Playwright** and **Behave**.

## Project Structure

- `features/` – Behave feature files and step implementations  
- `pages/` – Page Object Model classes for Hudl pages  
- `.env` – Environment variables (not committed) for username/password  
- `.gitignore` – Ignores `venv/`, `.env`, and cache files  

## Setup

1. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Add your .env file in the root with:

ini
Copy code
HUDL_USERNAME=your_email
HUDL_PASSWORD=your_password
Running Tests
bash
Copy code
behave
Tests include:

Invalid email scenario

Invalid password scenario

Login with valid credentials scenario

Notes
Keep your .env private; do not commit it.

Do not commit the venv/ folder.

Use the page object classes in pages/ for extending tests.

yaml
Copy code

---

You can save this as `README.md`, then:

```bash
git add README.md
git commit -m "Add README"
git push
