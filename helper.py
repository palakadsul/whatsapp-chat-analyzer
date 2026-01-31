from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
from collections import Counter

extract = URLExtract()


# ==========================
# FETCH STATS
# ==========================
def fetch_stats(selected_user, df):

    if selected_user != "overall":
        df = df[df["user"] == selected_user]

    num_messages = df.shape[0]

    words = []
    for message in df["message"]:
        words.extend(message.split())

    num_media_messages = df[
        df["message"].str.contains("omitted", case=False, na=False)
    ].shape[0]

    links = []
    for message in df["message"]:
        links.extend(extract.find_urls(message))

    return num_messages, len(words), num_media_messages, len(links)


# ==========================
# MOST BUSY USERS
# ==========================
def most_busy_users(df):
    temp = df[df["user"] != "group_notification"]
    return temp["user"].value_counts().head()


# ==========================
# WORD CLOUD
# ==========================
def create_wordcloud(selected_user, df):

    if selected_user != "overall":
        df = df[df["user"] == selected_user]

    temp = df[df["user"] != "group_notification"]
    temp = temp[temp["message"] != "<Media omitted>\n"]

    wc = WordCloud(
        width=500,
        height=500,
        min_font_size=10,
        background_color="white"
    )

    df_wc = wc.generate(
        temp["message"].str.cat(sep=" ")
    )

    return df_wc


# ==========================
# MOST COMMON WORDS ✅
# ==========================
def most_common_words(selected_user, df):

    f = open("stop_hinglish.txt", "r")
    stop_words = f.read().split("\n")

    if selected_user != "overall":
        df = df[df["user"] == selected_user]

    temp = df[df["user"] != "group_notification"]
    temp = temp[temp["message"] != "<Media omitted>\n"]

    words = []

    for message in temp["message"]:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)

    common_df = pd.DataFrame(
        Counter(words).most_common(20),
        columns=["word", "count"]
    )

    return common_df


# ==========================
# MONTHLY TIMELINE
# ==========================
def monthly_timeline(selected_user, df):

    if selected_user != "overall":
        df = df[df["user"] == selected_user]

    df["year"] = df["date"].dt.year
    df["month_num"] = df["date"].dt.month
    df["month"] = df["date"].dt.month_name()
    df["day_name"] = df["date"].dt.day_name()
    df["month"] = df["date"].dt.month_name()

    timeline = (
        df.groupby(["year", "month_num", "month"])
        .count()["message"]
        .reset_index()
    )

    time = []
    for i in range(timeline.shape[0]):
        time.append(
            timeline["month"][i] + "-" + str(timeline["year"][i])
        )

    timeline["time"] = time

    return timeline


# ==========================
# WEEK ACTIVITY MAP
# ==========================
def week_activity_map(selected_user, df):

    if selected_user != "overall":
        df = df[df["user"] == selected_user]

    return df["day_name"].value_counts()


# ==========================
# MONTH ACTIVITY MAP
# ==========================
def month_activity_map(selected_user, df):

    if selected_user != "overall":
        df = df[df["user"] == selected_user]

    return df["month"].value_counts()
