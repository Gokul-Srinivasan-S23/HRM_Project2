# OrangeHRM Automation Testing

## Overview

This project tests the OrangeHRM Demo website (`https://opensource-demo.orangehrmlive.com`) using Python, Selenium, and Pytest.

## Objective

The goal of this project is to automate basic OrangeHRM user actions like login, menu checks, user creation, user search, forgot password, my info, leave assignment, claim submission, and logout.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Pytest-HTML
- Pytest-Order
- OpenPyXL
- WebDriver Manager

## Features

- Uses Page Object Model (POM) so page locators and test code stay separate
- Reads multiple login credentials from an Excel file (`testData/LoginData.xlsx`)
- Supports Chrome, Firefox, and Edge browsers
- Uses explicit waits for page elements
- Saves test logs (`reports/automation.log`) and HTML test reports (`reports/report.html`)

## Project Architecture

The project is split into simple folders so each part has one job:

- `config/` stores the website URL, login details, browser name, and wait time
- `pages/` holds one class per page with its locators and actions, all using common wait helpers from `base_page.py`
- `testData/` holds the Excel file used for login tests
- `tests/` holds the 10 Pytest test scripts run in order (`1` to `10`)
- `utilities/` holds helper scripts to read config, read Excel data, and write logs
- `reports/` stores the generated HTML report and `automation.log`
- `conftest.py` opens the browser before each test and closes it after the test finishes

```text
HRM/
├── config/
│   └── config.ini
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── dashboard_page.py
│   ├── admin_page.py
│   ├── forgot_password_page.py
│   ├── my_info_page.py
│   ├── leave_page.py
│   └── claim_page.py
├── testData/
│   └── LoginData.xlsx
├── tests/
│   ├── test_login.py
│   ├── test_home_url.py
│   ├── test_login_fields.py
│   ├── test_main_menu.py
│   ├── test_create_user.py
│   ├── test_verify_user.py
│   ├── test_forgot_password.py
│   ├── test_my_info.py
│   ├── test_assign_leave.py
│   └── test_claim.py
├── utilities/
│   ├── read_config.py
│   ├── logger.py
│   └── excel_utils.py
├── reports/
│   ├── automation.log
│   └── report.html
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup and Usage

1. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```
2. Run all tests:
   ```bash
   pytest tests -v
   ```
3. Run tests on a specific browser (`chrome`, `firefox`, or `edge`):
   ```bash
   pytest tests -v --browser=chrome
   ```
4. Generate an HTML report:
   ```bash
   pytest tests -v --html=reports/report.html --self-contained-html
   ```

## Tests Covered

- `test_login.py` - Tests login with valid and invalid credentials from Excel and checks logout.
- `test_home_url.py` - Checks that the OrangeHRM home page URL opens without errors.
- `test_login_fields.py` - Checks that the username and password boxes are visible and enabled.
- `test_main_menu.py` - Verifies that all main sidebar menu options are visible and clickable after login.
- `test_create_user.py` - Creates a new ESS user in Admin, logs out, and logs in with the new user.
- `test_verify_user.py` - Searches for the newly created user in Admin User Management.
- `test_forgot_password.py` - Tests the Forgot Password link and checks the reset response page.
- `test_my_info.py` - Checks that all sub-menu tabs under My Info open their pages properly.
- `test_assign_leave.py` - Assigns leave to an employee and verifies it in the Leave List.
- `test_claim.py` - Logs in as an employee, submits a claim request, and checks it in My Claims.
