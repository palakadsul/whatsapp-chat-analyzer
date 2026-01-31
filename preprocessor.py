import re
import pandas as pd

def preprocess(data):

    pattern = r'\[(\d{2}/\d{2}/\d{2}),\s(\d{1,2}:\d{2}:\d{2}\s(?:AM|PM))\]\s'

    messages = re.split(pattern, data)[1:]

    dates, times, msgs = [], [], []

    for i in range(0, len(messages), 3):
        dates.append(messages[i])
        times.append(messages[i + 1])
        msgs.append(messages[i + 2])

    df = pd.DataFrame({
        "date": dates,
        "time": times,
        "user_message": msgs
    })

    users = []
    messages = []

    for message in df["user_message"]:
        entry = re.split(r"([\w\s]+?):\s", message)
        if entry[1:]:
            users.append(entry[1])
            messages.append(entry[2])
        else:
            users.append("group_notification")
            messages.append(entry[0])

    df["user"] = users
    df["message"] = messages
    df.drop(columns=["user_message"], inplace=True)


    df["date"] = pd.to_datetime(df["date"], format="%d/%m/%y")

    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month_name()
    df["month_num"] = df["date"].dt.month
    df["day"] = df["date"].dt.day
    df["day_name"] = df["date"].dt.day_name()


    # TIME FEATURES
    time_format = "%I:%M:%S %p"
    df["hour"] = pd.to_datetime(df["time"], format=time_format).dt.hour
    df["minute"] = pd.to_datetime(df["time"], format=time_format).dt.minute

    return df
