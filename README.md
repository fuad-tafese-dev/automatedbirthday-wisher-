# Automated Birthday Wisher

This is a Python script that automatically sends birthday emails to people in my `birthdays.csv` file. It checks today's date, and if it matches someone's birthday, it picks one of three letter templates at random, personalizes it with their name, and sends it through Gmail.

It uses Pandas to read the CSV, `datetime` to get today's date, and `smtplib` to send the email. The idea is to run it every day so I never forget a birthday.

## How to run it

You need Python:

```
pip install pandas
python main.py
```

Set your own `MY_EMAIL` and `MY_PASSWORD` values first, and add your people to `birthdays.csv`. Important: keep your email password in an environment variable or a local file that is not committed to GitHub — never push real passwords to a public repo.

Fuad Tafese — github.com/fuad-tafese-dev
