import datetime as dt
import smtplib
import pandas
import random

MY_EMAIL = "carolyn@gmail.com"
MY_PASSWORD = "880416"

now = dt.datetime.now()
today = (now.month, now.day)

data = pandas.read_csv("birthdays.csv")
birthdays_dict = {(data_row.month, data_row.day): data_row for (index, data_row) in data.iterrows()}

letter_list = ["letter_1.txt", "letter_2.txt", "letter_3.txt"]
letter = random.choice(letter_list)

if today in birthdays_dict:
    with open(f"letter_templates/{letter}") as file:
        content = file.read()
        content = content.replace("[NAME]", birthdays_dict[today]["name"])

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=birthdays_dict[today]["email"],
            msg=f"Subject:Happy Birthday\n\n{content}"
        )