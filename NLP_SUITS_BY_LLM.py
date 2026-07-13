import streamlit as st
from news_classification import news_classification,create_news_table_to_db
from food_sentiment import food_sentiment,create_database,create_food_table_to_db
from language_detection import language_detection,create_detect_table_to_db
from spam_classifier import spam_classifier,create_spam_table_to_db
from machine_translation import machine_translation,create_translate_table_to_db
import pandas as pd
import json
from datetime import datetime
import sqlite3


create_food_table_to_db()
create_database()
create_spam_table_to_db()
create_detect_table_to_db()
create_translate_table_to_db()
create_news_table_to_db()



st.set_page_config(layout="wide")

def load_file(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        return pd.read_csv(uploaded_file)

    elif file_name.endswith(".xlsx"):
        return pd.read_excel(uploaded_file)

    elif file_name.endswith(".xls"):
        return pd.read_excel(uploaded_file)

    elif file_name.endswith(".txt"):

        lines = uploaded_file.read().decode("utf-8").splitlines()

        return pd.DataFrame({"Text": lines})

    elif file_name.endswith(".json"):

        data = json.load(uploaded_file)

        return pd.DataFrame(data)

    return None


st.markdown("""
    <style>
    div.stDownloadButton > button {
        width: 100%;
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px;
        font-size: 18px;
        font-weight: bold;
        box-shadow: 0 4px 12px rgba(102,126,234,0.25);
        transition: all 0.3s ease;
    }

    div.stDownloadButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(102,126,234,0.35);
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown("""
    <style>

    /* Text Area Styling */
    .stTextArea textarea {
        background: #ffffff;
        color: #1f2937;
        border: 2px solid #667eea;
        border-radius: 15px;
        padding: 15px;
        font-size: 16px;
        font-weight: 500;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }

    .stTextArea textarea:focus {
        border: 2px solid #764ba2;
        box-shadow: 0 0 15px rgba(118,75,162,0.25);
    }

    /* Text Input Styling */
    .stTextInput input {
        background: #ffffff;
        color: #1f2937;
        border: 2px solid #667eea;
        border-radius: 15px;
        padding: 15px;
        font-size: 16px;
        font-weight: 500;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }

    .stTextInput input:focus {
        border: 2px solid #764ba2;
        box-shadow: 0 0 15px rgba(118,75,162,0.25);
    }

    </style>
    """, unsafe_allow_html=True)

st.markdown("""
    <div style="
        background: linear-gradient(90deg, #667eea, #764ba2);
        padding:20px;
        border-radius:12px;
        text-align:center;
        box-shadow:0px 4px 12px rgba(102,126,234,0.25);
    ">
        <h1 style="color:white; margin:0;">
            🚀 NLP Suite Using LLM
        </h1>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.markdown("""
    <style>
    .sidebar-banner {
        padding: 12px 15px;
        border-radius: 12px;
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        font-size: 20px;
        font-weight: bold;
        text-align: center;
        transition: all 0.4s ease;
        cursor: pointer;
        margin-bottom: 20px;
        box-shadow: 0px 4px 12px rgba(102,126,234,0.25);
    }

    .sidebar-banner:hover {
        background: linear-gradient(135deg, #7f8cff, #8a63c7);
        color: white;
        transform: scale(1.05);
        box-shadow: 0px 6px 16px rgba(102,126,234,0.35);
    }
    </style>

    <div class="sidebar-banner">
        🌿 Control Panel
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
    <style>

    /* File uploader container */
    .stFileUploader {
        border: 2px dashed #667eea;
        border-radius: 15px;
        padding: 20px;
        background: linear-gradient(135deg, #f8f9ff, #eef2ff);
        transition: all 0.4s ease;
    }

    /* Hover effect */
    .stFileUploader:hover {
        border: 2px solid #764ba2;
        box-shadow: 0 0 12px rgba(102,126,234,0.35);
    }

    /* Upload button */
    .stFileUploader button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        font-size: 16px;
        border-radius: 10px;
        padding: 8px 15px;
        border: none;
        transition: all 0.3s ease;
    }

    /* Button hover */
    .stFileUploader button:hover {
        background: linear-gradient(135deg, #7f8cff, #8a63c7);
        color: white;
        transform: scale(1.05);
    }

    /* Uploaded file text */
    .stFileUploader div {
        color: #1f2937;
        font-size: 16px;
    }

    </style>
    """, unsafe_allow_html=True)

st.markdown("""
    <style>
    div.stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 12px 28px;
        font-size: 18px;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.35);
    }

    div.stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 25px rgba(102, 126, 234, 0.5);
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown("""
<style>

/* Tab Container */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    background-color: #f8f9fc;
    padding: 10px;
    border-radius: 15px;
}

/* Normal Tab */
.stTabs [data-baseweb="tab"] {
    height: 50px;
    background-color: white;
    border-radius: 12px;
    color: #444;
    font-weight: 600;
    border: 1px solid #dbe2ef;
    padding: 0px 20px;
}

/* Hover */
.stTabs [data-baseweb="tab"]:hover {
    background-color: #eef2ff;
    color: #4f46e5;
}

/* Active Tab */
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg,#667eea,#764ba2);
    color: white !important;
    border: none;
}

</style>
""", unsafe_allow_html=True)



tab1,tab2,tab3,tab4,tab5=st.tabs([
    "📩 Spam Classifier",
    "🌐 Language Detection",
    "😊 Food Sentiment",
    "🌍 Machine Translation",
    "📰 News Classification"
]

)

with tab1:

    def download_spam_csv():

        con = sqlite3.connect("multi_project.db")

        df = pd.read_sql_query(
            "SELECT * FROM Spam_Classifier",
            con
        )

        csv = df.to_csv(index=False)

        st.download_button(
            label="📥 Download Spam Classifier Report (CSV)",
            data=csv,
            file_name="Spam_Classifier_report.csv",
            mime="text/csv"
        )

        con.close()

    st.write("### 📩 Spam Classification Analysis")

    # ==========================
    # Single Prediction
    # ==========================

    st.write("#### 🔍 Single Prediction")

    st.markdown("<br>", unsafe_allow_html=True)

    st.write(" Enter Input Message")


    message = st.text_area("",placeholder="Enter Your Message")

    if st.button("Predict Input Message"):

        Spam_classification, probability = spam_classifier(message)

        if Spam_classification.lower() == "spam":
            st.markdown("""
            <div style="
            background-color:#ff4b4b;
            color:white;
            padding:12px 18px;
            border-radius:12px;
            font-size:18px;
            font-weight:600;
            text-align:center;
            box-shadow:0px 4px 12px rgba(255,75,75,0.35);
            animation: blinker 1.2s linear infinite;
            ">
            🚨 SPAM DETECTED 🚨
            </div>

            <style>
            @keyframes blinker {
                50% { opacity: 0.7; }
            }
            </style>
            """, unsafe_allow_html=True)


            st.markdown("<br>", unsafe_allow_html=True)
            st.info(f"📊 Probability : {probability}")
            st.toast("🚨 Spam Detected!")

        else:
            st.markdown("""
            <div style="
            background-color:#28a745;
            color:white;
            padding:12px 18px;
            border-radius:12px;
            font-size:18px;
            font-weight:600;
            text-align:center;
            box-shadow:0px 4px 12px rgba(40,167,69,0.35);
            animation: blinker 1.2s linear infinite;
            ">
            🛡️ MESSAGE VERIFIED AS SAFE
            </div>

            <style>
            @keyframes blinker {
                50% { opacity: 0.7; }
            }
            </style>
            """, unsafe_allow_html=True)

            
            st.markdown("<br>", unsafe_allow_html=True)
            st.info(f"📊 Probability : {probability}")
            st.toast("✅ Safe Message")
            st.balloons()
            st.snow()

    st.divider()

    # ==========================
    # Bulk Prediction
    # ==========================

    st.write("#### 📂 Bulk Prediction")

    uploaded_file = st.file_uploader(
        "Upload CSV / Excel / TXT / JSON File",
        type=["csv","xlsx","xls","txt","json"],
        key="bulk_spam_file"
    )

    if uploaded_file:

        df = load_file(uploaded_file)

        st.dataframe(df.head())

        if st.button(
            "Run Bulk Prediction",
            key="bulk_spam_predict"
        ):

            results = []

            column_name = df.columns[0]

            for message in df[column_name]:

                Spam_classification, probability = spam_classifier(message)

                Date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


                results.append([
                    message,
                    Spam_classification,
                    round(probability, 2),
                    Date
                ])

            result_spam_df = pd.DataFrame(
                results,
                columns=[
                    "Message",
                    "Spam Classification",
                    "Probability",
                    "Date"
                ]
            )

            st.markdown("""
                <style>
                .custom-table th {
                    background-color: #ff4b4b;
                    color: white;
                    text-align: center;
                }
                </style>
                """, unsafe_allow_html=True)

            html_table = result_spam_df.to_html(classes="custom-table", index=False)

            st.markdown(html_table, unsafe_allow_html=True)

            csv = result_spam_df.to_csv(
                index=False
            )

            st.download_button(
                "⬇ Download Results",
                csv,
                "Spam_Classification_results.csv",
                "text/csv"
            )

    col1,col2,col3=st.columns(3)

    with col2:

        download_spam_csv()
    

with tab2:

    def download_detect_csv():

        con = sqlite3.connect("multi_project.db")

        df = pd.read_sql_query(
            "SELECT * FROM Language_Detection",
            con
        )

        csv = df.to_csv(index=False)

        st.download_button(
            label="📥 Download Language Detection Report (CSV)",
            data=csv,
            file_name="Language_Detection_report.csv",
            mime="text/csv"
        )

        con.close()

    st.write("### 🌐 Language Detection Analysis")

    # ==========================
    # Single Prediction
    # ==========================

    st.write("#### 🔍 Single Prediction")

    st.markdown("<br>", unsafe_allow_html=True)

    st.write(" Enter Text for Language Detection")


    Sentence = st.text_area("",placeholder="Enter Input Text")

    if st.button("Predict Language Detection"):

        Language_Detect, probability = language_detection(Sentence)

        st.markdown(f"""
        <div style="
        background: linear-gradient(135deg,#1f4037,#99f2c8);
        padding:12px;
        border-radius:12px;
        text-align:center;
        color:white;
        box-shadow:0px 3px 10px rgba(0,0,0,0.2);
        ">
            <div style="font-size:18px;font-weight:600;">
                🌐 Detected Language
            </div>
            <div style="font-size:28px;font-weight:bold;margin-top:5px;">
                {Language_Detect}
            </div>
        </div>
        """, unsafe_allow_html=True)


        st.markdown("<br>", unsafe_allow_html=True)

        st.info(f"Probability : {probability}")
        st.balloons()
        st.snow()

    st.divider()

    # ==========================
    # Bulk Prediction
    # ==========================

    st.write("#### 📂 Bulk Prediction")

    uploaded_file = st.file_uploader(
        "Upload CSV / Excel / TXT / JSON File",
        type=["csv","xlsx","xls","txt","json"],
        key="bulk_detect_file"
    )

    if uploaded_file:

        df = load_file(uploaded_file)

        st.dataframe(df.head())

        if st.button(
            "Run Bulk Prediction",
            key="bulk_detect_predict"
        ):

            results = []

            column_name = df.columns[0]

            for Sentence in df[column_name]:

                Language_Detect, probability = language_detection(Sentence)

                Date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


                results.append([
                    Sentence,
                    Language_Detect,
                    round(probability, 2),
                    Date
                ])

            result_detect_df = pd.DataFrame(
                results,
                columns=[
                    "Input Text",
                    "Detected Language ",
                    "Probability",
                    "Date"
                ]
            )

            st.markdown("""
                <style>
                .custom-table th {
                    background-color: #ff4b4b;
                    color: white;
                    text-align: center;
                }
                </style>
                """, unsafe_allow_html=True)

            html_table = result_detect_df.to_html(classes="custom-table", index=False)

            st.markdown(html_table, unsafe_allow_html=True)

            csv = result_detect_df.to_csv(
                index=False
            )

            st.download_button(
                "⬇ Download Results",
                csv,
                "Language_Detection_results.csv",
                "text/csv"
            )

    col1,col2,col3=st.columns(3)

    with col2:

        download_detect_csv()

    

with tab3:

    def download_food_csv():

        con = sqlite3.connect("multi_project.db")

        df = pd.read_sql_query(
            "SELECT * FROM Food_review",
            con
        )

        csv = df.to_csv(index=False)

        st.download_button(
            label="📥 Download Food Sentiment Report (CSV)",
            data=csv,
            file_name="food_sentiment_report.csv",
            mime="text/csv"
        )

        con.close()

    st.write("### 😊 Food Sentiment Analysis")

    # ==========================
    # Single Prediction
    # ==========================

    st.write("#### 🔍 Single Prediction")

    st.markdown("<br>", unsafe_allow_html=True)

    st.write(" Enter Your Review")


    review = st.text_area("",placeholder="Enter Your Food Review")

    if st.button("Predict Sentiment"):

        sentiment, probability = food_sentiment(review)

        if sentiment.lower()=="positive":
            st.markdown(f"""
            <div style="
            background: linear-gradient(135deg,#11998e,#38ef7d);
            color:white;
            padding:14px;
            border-radius:12px;
            text-align:center;
            box-shadow:0px 4px 12px rgba(56,239,125,0.35);
            font-size:20px;
            font-weight:bold;
            ">
            😊 POSITIVE SENTIMENT
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            st.info(f"Probability : {probability}")
            st.balloons()
            st.snow()

        elif sentiment.lower()=="negative":

            st.markdown("""
            <div style="
            background: linear-gradient(135deg,#ff416c,#ff4b2b);
            color:white;
            padding:14px;
            border-radius:12px;
            text-align:center;
            box-shadow:0px 4px 12px rgba(255,75,75,0.35);
            font-size:20px;
            font-weight:bold;
            animation: pulse 2s infinite;
            ">
            😠 NEGATIVE SENTIMENT
            </div>

            <style>
            @keyframes pulse {
                0% {
                    box-shadow: 0px 4px 12px rgba(255,75,75,0.25);
                }
                50% {
                    box-shadow: 0px 4px 18px rgba(255,75,75,0.45);
                }
                100% {
                    box-shadow: 0px 4px 12px rgba(255,75,75,0.25);
                }
            }
            </style>
                        
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            st.info(f"Probability : {probability}")

        elif sentiment.lower() == "neutral":

            st.markdown(f"""
            <div style="
            background: linear-gradient(135deg,#667eea,#764ba2);
            color:white;
            padding:14px;
            border-radius:12px;
            text-align:center;
            box-shadow:0px 4px 12px rgba(118,75,162,0.35);
            font-size:20px;
            font-weight:bold;
            ">
            😐 NEUTRAL SENTIMENT
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            st.info(f"Probability : {probability}")
                    

    st.divider()

    # ==========================
    # Bulk Prediction
    # ==========================

    st.write("#### 📂 Bulk Prediction")

    uploaded_file = st.file_uploader(
        "Upload CSV / Excel / TXT / JSON File",
        type=["csv","xlsx","xls","txt","json"],
        key="bulk_file"
    )

    if uploaded_file:

        df = load_file(uploaded_file)

        st.dataframe(df.head())

        if st.button(
            "Run Bulk Prediction",
            key="bulk_predict"
        ):

            results = []

            column_name = df.columns[0]

            for review in df[column_name]:

                sentiment, probability = food_sentiment(review)

                Date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


                results.append([
                    review,
                    sentiment,
                    round(probability, 2),
                    Date
                ])

            result_df = pd.DataFrame(
                results,
                columns=[
                    "Review",
                    "Sentiment",
                    "Probability",
                    "Date"
                ]
            )

            st.markdown("""
                <style>
                .custom-table th {
                    background-color: #ff4b4b;
                    color: white;
                    text-align: center;
                }
                </style>
                """, unsafe_allow_html=True)

            html_table = result_df.to_html(classes="custom-table", index=False)

            st.markdown(html_table, unsafe_allow_html=True)

            csv = result_df.to_csv(
                index=False
            )

            st.download_button(
                "⬇ Download Results",
                csv,
                "food_sentiment_results.csv",
                "text/csv"
            )

    col1,col2,col3=st.columns(3)

    with col2:

        download_food_csv()
        

with tab4:

    def download_translate_csv():

        con=sqlite3.connect("multi_project.db")

        df=pd.read_sql_query(
            "SELECT * FROM Machine_Translation",
            con
        )

        csv=df.to_csv(index=False)

        st.download_button(
            label="📥 Download Machine Translation Report (CSV)",
            data=csv,
            file_name="machine_Translation_report.csv",
            mime="text/csv"
        )

        con.close()

    st.write("### 🌍 Machine Translation Analysis")

    # ==========================
    # Single Prediction
    # ==========================

    st.write("#### 🔍 Single Prediction")

    st.markdown("<br>", unsafe_allow_html=True)

    st.write(" Enter Text for Translation")

    st.write()


    Input_Text = st.text_area("",placeholder="Enter Original Input Text")

    st.markdown("<br>", unsafe_allow_html=True)

    st.write(" Enter Targeted Language")


    targeted_language = st.text_input("",placeholder="Enter Target Language")

    if st.button("Predict Machine Translation"):

        machine_tranlate, probability = machine_translation(Input_Text,targeted_language)

        st.markdown(f"""
        <div style="
        background: linear-gradient(135deg,#141e30,#243b55);
        padding:14px;
        border-radius:14px;
        text-align:center;
        color:white;
        border:1px solid rgba(255,255,255,0.15);
        box-shadow:0px 4px 15px rgba(0,198,255,0.25);
        ">
            <div style="font-size:18px;font-weight:600;">
                🌍 Translated Text
            </div>
            <div style="font-size:28px;font-weight:bold;margin-top:5px;">
                {machine_tranlate}
            </div>
        </div>
        """, unsafe_allow_html=True)
        

        st.markdown("<br>", unsafe_allow_html=True)

        st.success(f"Probability : {probability}")
        st.balloons()
        st.snow()

    st.divider()

    # ==========================
    # Bulk Prediction
    # ==========================

    st.write("#### 📂 Bulk Prediction")

    uploaded_file = st.file_uploader(
        "Upload CSV / Excel / TXT / JSON File",
        type=["csv","xlsx","xls","txt","json"],
        key="bulk_translate_file"
    )

    if uploaded_file:

        df = load_file(uploaded_file)

        st.dataframe(df.head())

        if st.button(
            "Run Bulk Prediction",
            key="bulk_translate_predict"
        ):

            results = []

            column_name_1 = df.columns[0]
            column_name_2 = df.columns[1]



            for Input_Text,targeted_language in zip(
                df[column_name_1],
                df[column_name_2]
            ):

                machine_translate, probability = machine_translation(Input_Text,targeted_language)

                Date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


                results.append([
                    Input_Text,
                    targeted_language,
                    machine_translate,
                    round(probability, 2),
                    Date
                ])

            result_translate_df = pd.DataFrame(
                results,
                columns=[
                    "Input Text",
                    "Targeted Language",
                    "Machine Translation ",
                    "Probability",
                    "Date"
                ]
            )

            st.markdown("""
                <style>
                .custom-table th {
                    background-color: #ff4b4b;
                    color: white;
                    text-align: center;
                }
                </style>
                """, unsafe_allow_html=True)

            html_table = result_translate_df.to_html(classes="custom-table", index=False)

            st.markdown(html_table, unsafe_allow_html=True)

            csv = result_translate_df.to_csv(
                index=False
            )

            st.download_button(
                "⬇ Download Results",
                csv,
                "Machine_Translation_results.csv",
                "text/csv"
            )
    col1,col2,col3=st.columns(3)

    with col2:

        download_translate_csv()
    

with tab5:

    def download_News_csv():
        con=sqlite3.connect("multi_project.db")

        df=pd.read_sql_query(
            "SELECT * FROM News_classification;",
            con
        )

        csv=df.to_csv(index=False)

        st.download_button(
            label="📥 Download News Classification Report (CSV)",
            data=csv,
            file_name="News_Classification_report.csv",
            mime="text/csv"
        )
    st.write("### 📰 News Classification Analysis")

    # ==========================
    # Single Prediction
    # ==========================

    st.write("#### 🔍 Single Prediction")

    st.markdown("<br>", unsafe_allow_html=True)

    st.write(" Enter Catchy Headline")


    headline = st.text_area("",placeholder="Enter an Attention-Grabbing Headline")

    if st.button("Predict Headline"):

        news_category, probability = news_classification(headline)

        if news_category.upper() == "SPORTS":
            st.success(f"🏏 Category : {news_category}")
            st.info(f"📊 Probability : {probability}")
            st.balloons()
            st.snow()

        elif news_category.upper() == "POLITICS":
            st.error(f"🏛️ Category : {news_category}")
            st.info(f"📊 Probability : {probability}")
            st.balloons()
            st.snow()

        elif news_category.upper() == "ENTERTAINMENT":
            st.warning(f"🎬 Category : {news_category}")
            st.info(f"📊 Probability : {probability}")
            st.balloons()
            st.snow()

        elif news_category.upper() == "BUSINESS":
            st.info(f"💼 Category : {news_category}")
            st.info(f"📊 Probability : {probability}")
            st.balloons()
            st.snow()


        elif news_category.upper() == "TECHNOLOGY":
            st.markdown(
                f"""
                <div style="
                    background-color:#00BCD4;
                    padding:15px;
                    border-radius:10px;
                    color:white;
                    font-weight:bold;
                    font-size:18px;">
                    💻 Category : {news_category}
                </div>
                """,
                unsafe_allow_html=True
            )
            st.info(f"📊 Probability : {probability}")
            st.balloons()
            st.snow()

        elif news_category.upper() == "RELIGIOUS":
            st.markdown(
                f"""
                <div style="
                    background-color:#FF9800;
                    padding:15px;
                    border-radius:10px;
                    color:white;
                    font-weight:bold;
                    font-size:18px;">
                    🕉️ Category : {news_category}
                </div>
                """,
                unsafe_allow_html=True
            )
            st.info(f"📊 Probability : {probability}")
            st.balloons()
            st.snow()

        else:
            st.warning(f"Category : {news_category}")
            st.info(f"📊 Probability : {probability}")

    st.divider()

    # ==========================
    # Bulk Prediction
    # ==========================

    st.write("#### 📂 Bulk Prediction")

    uploaded_file = st.file_uploader(
        "Upload CSV / Excel / TXT / JSON File",
        type=["csv","xlsx","xls","txt","json"],
        key="bulk_news_file"
    )

    if uploaded_file:

        df = load_file(uploaded_file)

        st.dataframe(df.head())

        if st.button(
            "Run Bulk Prediction",
            key="bulk_news_predict"
        ):

            results = []

            column_name = df.columns[0]

            for headline in df[column_name]:

                news_classifier, probability = news_classification(headline)

                Date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


                results.append([
                    headline,
                    news_classifier,
                    round(probability, 2),
                    Date
                ])

            result_news_df = pd.DataFrame(
                results,
                columns=[
                    "Headline",
                    "News Classification",
                    "Probability",
                    "Date"
                ]
            )

            st.markdown("""
                <style>
                .custom-table th {
                    background-color: #ff4b4b;
                    color: white;
                    text-align: center;
                }
                </style>
                """, unsafe_allow_html=True)

            html_table = result_news_df.to_html(classes="custom-table", index=False)

            st.markdown(html_table, unsafe_allow_html=True)

            csv = result_news_df.to_csv(
                index=False
            )

            st.download_button(
                "⬇ Download Results",
                csv,
                "news_Classification_results.csv",
                "text/csv"
            )

st.sidebar.image("multi_project.png")


st.sidebar.markdown("## 👋 Welcome")
st.sidebar.write("Explore the NLP Suite powered by LLM.")
st.sidebar.write("====================================")

st.sidebar.markdown("## 🚀 NLP Suite Using LLM")
st.sidebar.write("Perform multiple NLP tasks with AI-powered intelligence.")
st.sidebar.write("====================================")

st.sidebar.markdown("## 🤖 Available Applications")

st.sidebar.write("🌐 Machine Translation")
st.sidebar.write("Translate text into your target language.")

st.sidebar.write("😊 Food Sentiment Analysis")
st.sidebar.write("Analyze food & restaurant reviews.")

st.sidebar.write("📩 Spam Classifier")
st.sidebar.write("Detect Spam or Ham messages.")

st.sidebar.write("📰 News Classification")
st.sidebar.write("Classify news into predefined categories.")

st.sidebar.write("🌍 Language Detection")
st.sidebar.write("Identify the language of any text.")

st.sidebar.write("====================================")

st.sidebar.markdown("## ✨ Features")
st.sidebar.write("✔ AI-Powered Predictions")
st.sidebar.write("✔ Structured LLM Outputs")
st.sidebar.write("✔ Fast & Accurate Results")
st.sidebar.write("✔ Multiple NLP Tasks")
st.sidebar.write("✔ Easy-to-Use Interface")
st.sidebar.write("====================================")

st.sidebar.markdown("## 📌 Supported Tasks")
st.sidebar.write("• Machine Translation")
st.sidebar.write("• Sentiment Analysis")
st.sidebar.write("• Spam Detection")
st.sidebar.write("• News Categorization")
st.sidebar.write("• Language Identification")
st.sidebar.write("====================================")

st.sidebar.markdown("## 📖 How to Use?")
st.sidebar.write("1. Select a task from the dashboard")
st.sidebar.write("2. Enter your text input")
st.sidebar.write("3. Click Predict / Analyze")
st.sidebar.write("4. View AI-generated results")
st.sidebar.write("====================================")

st.sidebar.markdown("## 🎯 Why Choose This NLP Suite?")
st.sidebar.write("• Powered by GPT-4o-mini")
st.sidebar.write("• High Accuracy Predictions")
st.sidebar.write("• Confidence Score Support")
st.sidebar.write("• SQLite Database Integration")
st.sidebar.write("• Modern User Interface")
st.sidebar.write("====================================")

st.sidebar.markdown("## 🧑‍💻 Developer")
st.sidebar.write("Dev Varshney")
st.sidebar.write("AI / ML Engineer 🚀")
st.sidebar.write("====================================")

st.sidebar.markdown("## 📞 Contact")
st.sidebar.write("📱 9058068999")
st.sidebar.write("📧 varshneyd110@gmail.com")
st.sidebar.write("====================================")

st.markdown("""
        <style>
        @keyframes fadeText {
            0% {opacity: 0;}
            5% {opacity: 1;}
            12% {opacity: 1;}
            17% {opacity: 0;}
            100% {opacity: 0;}
        }

        .text-container {
            position: relative;
            height: 40px;
            text-align: left;
            color: #00c6ff;
            font-size: 22px;
            font-weight: bold;
            margin-top: 40px;
            overflow: hidden; /* 🔥 important */
        }

        .text-container span {
            position: absolute;
            width: 100%;
            opacity: 0;
            animation: fadeText 16s linear infinite; /* 🔥 total = 8 × 2s */
        }

        /* Proper spacing */
        .text-container span:nth-child(1) { animation-delay: 0s; }
        .text-container span:nth-child(2) { animation-delay: 2s; }
        .text-container span:nth-child(3) { animation-delay: 4s; }
        .text-container span:nth-child(4) { animation-delay: 6s; }
        .text-container span:nth-child(5) { animation-delay: 8s; }
        .text-container span:nth-child(6) { animation-delay: 10s; }
        .text-container span:nth-child(7) { animation-delay: 12s; }
        .text-container span:nth-child(8) { animation-delay: 14s; }
        </style>

        <div class="text-container">
            <span>🚀 All-in-One NLP Suite Using LLM</span>
            <span>🌐 Translate Text Across Multiple Languages</span>
            <span>😊 Analyze Food & Restaurant Reviews</span>
            <span>📩 Detect Spam and Ham Messages</span>
            <span>📰 Classify News into Smart Categories</span>
            <span>🌍 Detect Languages Instantly</span>
            <span>🤖 Powered by GPT-4o-mini & LangChain</span>
            <span>=⚡ Fast, Accurate & Intelligent Predictions</span>
        </div>
        """, unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #1f4037, #99f2c8);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        margin-top: 40px;
    ">
        <h4>🤖 NLP Applications</h4>
        <h2>5 Modules</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #141e30, #243b55);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        margin-top: 40px;
    ">
        <h4>🎯 LLM Accuracy</h4>
        <h2>98%+</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #42275a, #734b6d);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        margin-top: 40px;
    ">
        <h4>⚡ AI Powered Tasks</h4>
        <h2>24/7</h2>
    </div>
    """, unsafe_allow_html=True)
