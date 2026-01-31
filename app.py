import streamlit as st
import preprocessor
import helper
import matplotlib.pyplot as plt

st.sidebar.title("WhatsApp Chat Analyzer")

uploaded_file = st.sidebar.file_uploader("Choose a file")

if uploaded_file is not None:

    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")

    df = preprocessor.preprocess(data)

    # ======================
    # USERS
    # ======================
    user_list = df['user'].unique().tolist()
    user_list.sort()
    user_list.insert(0, "overall")

    selected_user = st.sidebar.selectbox(
        "Show analysis with respect to",
        user_list
    )

    if st.sidebar.button("Show Analysis"):

        # ======================
        # FETCH STATS
        # ======================
        num_messages, words, num_media, num_links = helper.fetch_stats(
            selected_user, df
        )
        st.title('Top Statistics')
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.header("Total Messages")
            st.title(num_messages)

        with col2:
            st.header("Total Words")
            st.title(words)

        with col3:
            st.header("Media Shared")
            st.title(num_media)

        with col4:
            st.header("Links Shared")
            st.title(num_links)

        # ======================
        # MOST BUSY USERS
        # ======================
        if selected_user == "overall":

            st.title("Most Busy Users")

            x = helper.most_busy_users(df)

            fig, ax = plt.subplots()
            ax.bar(x.index, x.values)
            plt.xticks(rotation="vertical")
            st.pyplot(fig)

        # ======================
        # WORD CLOUD
        # ======================
        st.title("Word Cloud")

        df_wc = helper.create_wordcloud(selected_user, df)

        fig, ax = plt.subplots()
        ax.imshow(df_wc)
        plt.axis("off")
        st.pyplot(fig)

        # ======================
        # MOST COMMON WORDS ✅ FIXED
        # ======================
        st.title("Most Common Words")

        common_df = helper.most_common_words(selected_user, df)

        fig, ax = plt.subplots()
        ax.bar(common_df["word"], common_df["count"])
        plt.xticks(rotation="vertical")
        st.pyplot(fig)

        st.dataframe(common_df)

        # ======================
        # ACTIVITY MAP
        # ======================
        st.title("Activity Map")

        col1, col2 = st.columns(2)

        with col1:
            st.header("Most Busy Day")

            busy_day = helper.week_activity_map(selected_user, df)

            fig, ax = plt.subplots()
            ax.bar(busy_day.index, busy_day.values)
            plt.xticks(rotation="vertical")
            st.pyplot(fig)

        with col2:
            st.header("Most Busy Month")

            busy_month = helper.month_activity_map(selected_user, df)

            fig, ax = plt.subplots()
            ax.bar(busy_month.index, busy_month.values)
            plt.xticks(rotation="vertical")
            st.pyplot(fig)
