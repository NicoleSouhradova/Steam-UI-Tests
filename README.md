# Steam Playwright Tests

This project contains five automated UI tests for the Steam Store website. The tests are written in Python using Playwright and pytest and were developed in Visual Studio Code.


## Technologies

- Visual Studio Code 1.131.0
- Python 3.14.3
- Pytest 9.0.3
- Playwright 1.60.0


## Project Structure

Steam_tests/
- test_steam.py
- README.md
- .gitignore
- LICENSE


## Tests

### Test 1 - Hover Store Menu

Verifies that hovering the cursor over the Store menu displays the submenu.

### Test 2 - Text Input/Search

Verifies that the user can search for a game using a search keyword.

### Test 3 - Page Change Language

Verifies that the user can change the website's default language from English to Czech.

### Test 4 - Accept Cookies

Verifies that the cookie banner disappears after accepting cookies.

### Test 5 - QR Code Refresh

Verifies that the login QR code automatically refreshes and changes its source after a specific time limit.


## How To Run The Project
1. Install Visual Studio Code from code.visualstudio.com (or use another code editor).
2. Install Python from python.org. During installation select **Add Python to PATH**.
3. Install the official Python extension for Visual Studio Code.
4. Install the pytest-playwright package:
    ```bash
    pip install pytest-playwright
    ```
5. Install Playwright browsers: 
    ```bash
    python -m playwright install
    ```
6. Install pytest: 
    ```bash
    pip install pytest
    ```
7. Run the tests: 
    ```bash
    python -m pytest
    ```

## Expected Results

All five tests should pass successfully.