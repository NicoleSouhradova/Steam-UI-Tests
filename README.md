# Steam Playwright Tests

This project contains five automated UI tests for the Steam Store website. The tests are written in Python using Playwright and pytest and were developed in Visual Studio Code.


## Technologies

- Visual Studio Code 1.150.0
- Python 3.13.14
- pytest 9.0.3
- Playwright 1.60.0
- pytest-playwright 0.8.0


## Project Structure

Steam_tests/
- .gitignore
- LICENSE
- README.md
- conftest.py
- requirements.txt
- test_steam.py


## Project Files

### conftest.py

Contains a pytest fixture called `steam_page`, which opens the Steam Store homepage before each test. Each test runs in a new browser session.

### requirements.txt

Contains a list of Python packages and their versions needed to run the tests.

### test_steam.py

Contains five automated UI tests for the Steam Store website.


## Tests

### Test 1 - Hover Store Menu

Verifies that hovering the cursor over the Store menu displays the submenu.

### Test 2 - Text Input/Search

Verifies that the user can search for a game by entering `Mass Effect` into the search field. The test checks if the search term appears in the URL.

### Test 3 - Page Change Language

Verifies that the user can change the website's default language from English to Czech.

### Test 4 - Accept Cookies

Verifies that the cookie banner disappears after accepting cookies.

### Test 5 - QR Code Refresh

Verifies that the login QR code is visible and its image source changes automatically within 35 seconds.


## How To Run The Project
1. Install Visual Studio Code from code.visualstudio.com or use another code editor (optional).
2. Install Python from python.org. During installation select **Add Python to PATH** if available.
3. Download or clone the project.
4. Open a terminal in the project folder.
5. Install the required Python packages:

    ```bash
    python -m pip install -r requirements.txt
    ```
6. Install Playwright browsers:
    ```bash
    python -m playwright install
    ```
7. Run the tests:
    ```bash
    python -m pytest
    ```

## Expected Results

All five tests should pass successfully.

```text
5 passed
```
