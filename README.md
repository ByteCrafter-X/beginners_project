# Beginners Project

A small collection of beginner-friendly Python command-line scripts demonstrating basic input/output, control flow, and using an external HTTP library.

Contents
--------

This workspace contains three small CLI apps (each is standalone):

- `calculator_app.py` — an interactive calculator with a playful registration/login flow. The script generates a temporary password using parts of your name, birthday and a symbol, then lets you perform add/subtract/multiply/divide operations.

- `simple_image_download_app.py` — downloads placeholder images from https://picsum.photos by sequential ID. It asks how many images to download and saves them as `image 0.jpg`, `image 1.jpg`, ...

- `to_do_app.py` — a minimal to-do list CLI where you can add, view, and delete tasks during the program run.

Prerequisites
-------------

- Python 3.7 or newer. Check with `python --version` in PowerShell.
- The `requests` library (used by `simple_image_download_app.py`). See `requirements.txt`.

Quick setup (PowerShell)
------------------------

Open PowerShell in the project folder (`d:\beginners_project`) and optionally create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Running the scripts
-------------------

Run any script with Python from the project folder. Examples:

```powershell
python .\calculator_app.py
python .\simple_image_download_app.py
python .\to_do_app.py
```

Short usage examples and expected behavior
-----------------------------------------

- calculator_app.py
	- When started it asks for your full name, birthday, and age. It then generates a random password (combining parts of your input) and asks you to log in using the generated username/password.
	- After login you can choose an operation (Add, Subtract, Multiply, Divide) and input two numbers.
	- Example interaction (abbreviated):

```
Enter your fullname: Alice Doe
Enter your birthday: 2000-01-01
Enter your age: 25
This is your calculator password: Doe2#
This is your user name: Alice
Enter your user name: Alice
Enter your password: Doe2#
|___CALCULATOR APP___|
1.Add (+)
2.Subtract (-)
3.Multiply (*)
4.Divide (/)
5.Exit
Enter your choice: 1
Enter your first number: 4
Enter your second number: 3
Result: 7.0
```

- simple_image_download_app.py
	- Prompts: "how much you want to download image:" — enter a positive integer.
	- Downloads that many images using sequential IDs starting at 0 and saves them as `image 0.jpg`, `image 1.jpg`, etc.
	- Example:

```
how much you want to download image: 3
Image download successfully
Image download successfully
Image download successfully
```

- to_do_app.py
	- Interactive menu: Add, View, Delete, Exit. Tasks are kept in memory while the program runs.
	- Example:

```
1. ADD TASK
2. VIEW TASK
3. DELETE TASK
4. EXIT
Enter your choice: 1
Enter your task: Buy milk
Enter your choice: 2
1. Buy milk
```

Troubleshooting
---------------

- Permission errors writing files: make sure you have write permission in the folder where you run the scripts.
- `requests` not found: ensure dependencies were installed (`pip install -r requirements.txt`). If using a virtual environment, confirm it is activated.
- Network errors downloading images: check your internet connection and any firewall/proxy settings.

Suggested small improvements you might consider
--------------------------------------------

- Add argument parsing (`argparse`) so `simple_image_download_app.py` can accept `--images 5` instead of prompting.
- Save the to-do list to disk (JSON or text) to persist tasks across runs.
- Improve filenames for the downloaded images to include the remote image ID or timestamp.

Next steps I can do for you (pick any)
-------------------------------------

1. Expand `simple_image_download_app.py` with retries and nicer filenames.
2. Add `argparse` flags to the scripts for non-interactive runs.
3. Persist `to_do_app.py` tasks to a `tasks.json` file.
4. Add basic unit tests or small runner examples.

If you want one of those, tell me which and I’ll implement it.