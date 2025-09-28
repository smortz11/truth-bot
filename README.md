# Truth Bot

A Python bot that monitors Donald Trump's Truth Social account for posts containing finance / economy-related keywords, and sends you an SMS alert when something relevant appears.

---

## Table of Contents

- [Features](#features)
- [Motivation & Context](#motivation--context)
- [Setup & Installation](#setup--installation)
- [Usage](#usage)
- [License](#license)

---

## Features

- Scrapes posts from Trump's feed on Truth Social (headless browser)
- Filters posts by important keywords (stocks, market, economy, etc.)
- Avoids duplicate alerts using post hashing + a `seen.txt` file
- Sends alert via email-to-SMS gateway (so you get a text on your phone)
- Easily configurable credentials via `.env`

---

## Motivation & Context

Why build this? There have been recent events that show how influential social media posts are from powerful figures **can move markets**. One notable example:

---
### April 2025: Tariff U-turn and Potential Market Manipulation

- On **April 2, 2025**, President Trump announced sweeping new tariffs in what was dubbed "Liberation Day", triggering global market drops.
- On **April 9**, Trump posted on Truth Social:

```THIS IS A GREAT TIME TO BUY!!! DJT```

- A few hours later, he announced a pause on most of those tariffs, which caused a sharp market rebound. Stock indices like the S&P 500 and Nasdaq surged.

This bot aims to help you keep tabs on similar rapid posts or announcements so you can see these patterns in real time.

---

## Setup & Installation

1. Clone the repository:

```bash
git clone https://github.com/smortz11/truth-bot.git
cd truth-bot
```

2. Create a virtual environment:

```powershell
python -m venv .venv
```

3. Activate the venv:
- On Windows (cmd):

    ```cmd
    .venv\Scripts\activate
    ```
  
- On PowerShell:

    ```powershell
    . .venv\Scripts\Activate.ps1
    ```
  
- On Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```
  
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root with content like:

```ini
FROM_EMAIL=your_email@gmail.com
APP_PASSWORD=your_gmail_app_password
TO_SMS=1234567890@your_carrier_sms_gateway.com
```

---

## Usage

- Run the bot:

```bash
python truth-bot.py
```
- If configured correctly, when it sees a **new** post matching your keywords, it will print the post and send an SMS (via the email gateway) with the first ~150 characters.
- You can schedule it (e.g. with Task Scheduler on Windows or cron on Linux) to run periodically so you don't have to manually invoke it.

---

## License
This project is licensed under the MIT license.

Feel free to use, modify, and distribute - just give credit where it's due.