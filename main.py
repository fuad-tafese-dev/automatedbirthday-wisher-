from datetime import datetime
import pandas as pd
from random import randint
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.


# Email details
sender_email = "mensurzubeyr87@gmail.com"
password = "oumw zcxq klbj jxcn"
# 🎂 Set your birthday (month, day, and time)
# birthday_month = 7
# birthday_day = 14

# 🕒 Get current date and time

today = datetime.now()
today_month = today.month
today_day = today.day


# Read the CSV into a DataFrame
df = pd.read_csv('birthdays.csv')

# Filter rows where the birthday matches today's month and day
matches = df[(df['month'] == today_month) & (df['day'] == today_day)]

# Check and print results
if not matches.empty:
    for _, row in matches.iterrows():
        print(f"🎉 Today is {row['name']}'s birthday! Send an email to {row['email']}.")
        letters_path = f"./letter_templates/letter_{randint(1, 3)}.txt"
        # 1. Open the file and read its content
        with open(letters_path) as letter:
            content = letter.read()

        # 2. Replace the target text
        letter_for_individual = content.replace("[NAME]", row['name'])
        receiver_email = row['email']
        # Create the email message
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = receiver_email
        message["Subject"] = "🎉🎉🎉Happy birthday!"

        # Email body
        body = letter_for_individual
        message.attach(MIMEText(body, "plain"))
        # Send the email
        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()  # Secure the connection
                server.login(sender_email, password)  # Login
                server.sendmail(sender_email, receiver_email, message.as_string())
                print("✅ Email sent successfully!")
        except Exception as e:
            print("❌ Failed to send email:", e)
else:
    print("⏳ No birthdays today.")





