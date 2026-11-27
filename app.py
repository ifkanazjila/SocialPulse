import re
import textwrap
import joblib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="SocialPulse | Sentiment Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


@st.cache_resource
def load_model():
    return joblib.load(Path("models/socialpulse_model.pkl"))


model = load_model()


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"@\w+", " ", text)
    text = re.sub(r"#\w+", " ", text)
    text = re.sub(r"\d+", " ", text)
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\\_", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def show_title(title, subtitle):
    st.markdown(
        f'<p class="main-title">{title}</p>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<p class="subtitle">{subtitle}</p>',
        unsafe_allow_html=True
    )


def metric_card(label, value, description):
    card_html = textwrap.dedent(f"""
        <div class="info-card">
            <div class="info-label">{label}</div>
            <div class="info-value">{value}</div>
            <div class="info-description">{description}</div>
        </div>
    """).strip()

    st.markdown(card_html, unsafe_allow_html=True)


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

.stApp,
[data-testid="stMain"] {
    background: #FFF9F6;
    color: #59443D;
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background-color: #FFF9F6;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #E5EEDC 0%, #F8E8ED 100%);
    border-right: 1px solid #E8C9D3;
}

[data-testid="stSidebar"] * {
    color: #59443D;
}

[data-testid="stSidebar"] h1 {
    font-family: 'Playfair Display', serif;
    font-size: 30px;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #8B7468 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #D6C8BC;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 10px 12px;
    border-radius: 9px;
    background: rgba(255, 254, 252, 0.62);
    border: 1px solid transparent;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #F7E3EA;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #F8DCE5;
    border: 1px solid #E8B9C9;
    box-shadow: 0 3px 10px rgba(146, 112, 95, 0.08);
}

.main .block-container {
    padding-top: 3rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

.main-title {
    font-family: 'Playfair Display', serif;
    font-size: 46px;
    font-weight: 700;
    color: #59443D;
    margin-bottom: 5px;
}

.subtitle {
    color: #927B70;
    font-size: 16px;
}

.section-title {
    font-family: 'Playfair Display', serif;
    color: #59443D;
    font-size: 27px;
    font-weight: 600;
}

.body-text {
    color: #79665D;
    font-size: 15px;
    line-height: 1.8;
}

.info-card {
    background: linear-gradient(145deg, #FFFEFC 0%, #FDF1F4 100%);
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #EAD8D5;
    min-height: 145px;
    box-shadow: 0 5px 18px rgba(89, 68, 61, 0.06);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.info-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 22px rgba(89, 68, 61, 0.10);
}

.info-label {
    color: #94786F;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.4px;
}

.info-value {
    color: #59443D;
    font-size: 29px;
    font-weight: 700;
    margin-top: 15px;
}

.info-description {
    color: #A18C82;
    font-size: 13px;
    margin-top: 5px;
}

.about-card {
    background: linear-gradient(120deg, #FCEBF0 0%, #EAF1E5 100%);
    padding: 25px 28px;
    border-radius: 15px;
    border: 1px solid #E8D8CF;
}

.stTextArea textarea,
.stTextInput input {
    background-color: #FFFEFC !important;
    color: #59443D !important;
    -webkit-text-fill-color: #59443D !important;
    caret-color: #59443D !important;
    border: 1px solid #E8C9D3 !important;
    border-radius: 12px !important;
}

.stTextArea textarea::placeholder {
    color: #A88F91 !important;
    -webkit-text-fill-color: #A88F91 !important;
    opacity: 1 !important;
}

.stButton > button,
.stDownloadButton > button {
    background: #92705F !important;
    color: #FFFFFF !important;
    border: 1px solid #92705F !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    min-height: 44px;
    transition: all 0.2s ease;
}

.stButton > button *,
.stDownloadButton > button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #755748 !important;
    border-color: #755748 !important;
    transform: translateY(-1px);
}

[data-testid="stFileUploader"] section {
    background: #92705F !important;
    border: 1px dashed #D99AAF !important;
    border-radius: 14px;
}

[data-testid="stFileUploader"] section,
[data-testid="stFileUploader"] section *,
[data-testid="stFileUploader"] section small,
[data-testid="stFileUploader"] section button,
[data-testid="stFileUploader"] section button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

[data-testid="stFileUploader"] section button {
    background: #755748 !important;
    border: 1px solid #FFFFFF !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #EAD8D5;
    border-radius: 12px;
    overflow: hidden;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

[data-testid="stAlert"][data-baseweb="notification"],
[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] *,
[data-testid="stAlert"] p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

[data-testid="stAlert"]:has(svg) {
    background: #92705F !important;
    border: 1px solid #755748 !important;
}

.stProgress > div > div > div > div {
    background-color: #A7BE9A;
}

h1, h2, h3, h4, p, label {
    color: #59443D;
}

[data-testid="stMetric"] {
    background: #FFFEFC;
    border: 1px solid #EAD8D5;
    padding: 14px;
    border-radius: 12px;
}

/* Force navbar arrow icon color */
[data-testid="stExpandSidebarButton"] button svg,
[data-testid="stSidebarCollapseButton"] button svg,
[data-testid="stExpandSidebarButton"] svg,
[data-testid="stSidebarCollapseButton"] svg {
    color: #B85F7D !important;
    fill: #B85F7D !important;
    stroke: #B85F7D !important;
    opacity: 1 !important;
}

[data-testid="stExpandSidebarButton"] svg *,
[data-testid="stSidebarCollapseButton"] svg * {
    color: #B85F7D !important;
    fill: #B85F7D !important;
    stroke: #B85F7D !important;
    opacity: 1 !important;
}

[data-testid="stExpandSidebarButton"] button,
[data-testid="stSidebarCollapseButton"] button {
    color: #B85F7D !important;
    -webkit-text-fill-color: #B85F7D !important;
}

[data-testid="stExpandSidebarButton"] button:hover svg *,
[data-testid="stSidebarCollapseButton"] button:hover svg * {
    color: #A94F70 !important;
    fill: #A94F70 !important;
    stroke: #A94F70 !important;
}

[data-testid="stSidebarCollapseButton"] button svg,
[data-testid="stExpandSidebarButton"] button svg,
[data-testid="stHeader"] button[aria-label="Close sidebar"] svg,
[data-testid="stHeader"] button[aria-label="Open sidebar"] svg {
    color: #D77998 !important;
    fill: #D77998 !important;
    stroke: #D77998 !important;
}

[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="stExpandSidebarButton"] button:hover,
[data-testid="stHeader"] button[aria-label="Close sidebar"]:hover,
[data-testid="stHeader"] button[aria-label="Open sidebar"]:hover {
    color: #B85F7D !important;
    background-color: #F3C9D7 !important;
    border-color: #B85F7D !important;
}

[data-testid="stSidebarCollapseButton"] button:hover svg,
[data-testid="stExpandSidebarButton"] button:hover svg,
[data-testid="stHeader"] button[aria-label="Close sidebar"]:hover svg,
[data-testid="stHeader"] button[aria-label="Open sidebar"]:hover svg {
    color: #B85F7D !important;
    fill: #B85F7D !important;
    stroke: #B85F7D !important;
}

hr {
    border-color: #EAD8D5;
}

footer {
    visibility: hidden;
}

/* Collapsed Sidebar Toggle */
[data-testid="stSidebarCollapsedControl"] button {
    background-color: #F8DCE5 !important;
    border: 1px solid #D77998 !important;
    border-radius: 9px !important;
}

/* Change >> icon to dark pink */
[data-testid="stSidebarCollapsedControl"] button svg {
    filter: brightness(0) saturate(100%)
            invert(43%) sepia(19%) saturate(1200%)
            hue-rotate(290deg) brightness(85%) contrast(90%) !important;
    opacity: 1 !important;
}

/* Hover */
[data-testid="stSidebarCollapsedControl"] button:hover {
    background-color: #F3C9D7 !important;
    border-color: #B85F7D !important;
}
</style>
""", unsafe_allow_html=True)


if "batch_results" not in st.session_state:
    st.session_state.batch_results = None

if "single_history" not in st.session_state:
    st.session_state.single_history = []


with st.sidebar:
    st.markdown("# SocialPulse")
    st.caption("INDONESIAN SENTIMENT ANALYTICS")
    st.divider()
    st.markdown("### Navigation")

    selected_page = st.radio(
        "Navigation Menu",
        [
            "🏠 Dashboard",
            "✍️ Single Prediction",
            "📁 Batch Prediction",
            "📈 Sentiment Analytics"
        ],
        label_visibility="collapsed"
    )

    st.divider()
    st.caption("MACHINE LEARNING PROJECT")
    st.caption("Powered by TF-IDF & Linear SVM")


if selected_page == "🏠 Dashboard":

    show_title(
        "SocialPulse Dashboard",
        "Understand public sentiment through Indonesian text analysis."
    )

    st.divider()

    st.markdown(
        '<p class="section-title">Welcome to SocialPulse</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="body-text">SocialPulse is an Indonesian social media sentiment analysis application that uses Machine Learning to classify text into positive, negative, and neutral sentiments.</p>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card("Model", "Linear SVM", "Machine Learning Classifier")

    with col2:
        metric_card("Vectorization", "TF-IDF", "Text Feature Extraction")

    with col3:
        metric_card("Sentiment Classes", "3 Classes", "Positive, Negative, Neutral")

    st.write("")
    st.divider()

    st.markdown(
        '<p class="section-title">About This Project</p>',
        unsafe_allow_html=True
    )

    about_html = textwrap.dedent("""
        <div class="about-card">
            <p class="body-text">
                This project explores how Machine Learning can be used to analyze
                Indonesian-language text and identify public sentiment.
                The model was trained using the IndoNLU SmSA dataset and uses
                TF-IDF for text representation with Linear Support Vector Machine
                as its classification algorithm.
            </p>
        </div>
    """).strip()

    st.markdown(about_html, unsafe_allow_html=True)


elif selected_page == "✍️ Single Prediction":

    show_title(
        "Single Prediction",
        "Analyze the sentiment of a single Indonesian text."
    )

    st.divider()

    st.markdown(
        '<p class="section-title">Analyze Your Text</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="body-text">Enter an Indonesian sentence or social media comment below to identify its sentiment.</p>',
        unsafe_allow_html=True
    )

    user_text = st.text_area(
        "Input Text",
        placeholder="Contoh: Pelayanannya sangat bagus dan memuaskan!",
        height=150,
        max_chars=2000
    )

    if st.button("Analyze Sentiment", use_container_width=True):

        if not user_text.strip():
            st.warning("Please enter some text before analyzing.")

        else:
            cleaned_text = clean_text(user_text)

            if not cleaned_text:
                st.warning("The text does not contain usable words after preprocessing.")

            else:
                prediction = model.predict([cleaned_text])[0]

                st.session_state.single_history.append({
                    "text": user_text,
                    "sentiment": prediction
                })

                st.divider()

                st.markdown(
                    '<p class="section-title">Prediction Result</p>',
                    unsafe_allow_html=True
                )

                with st.container(border=True):
                    st.markdown("**Analyzed Text**")
                    st.write(user_text)
                    st.divider()
                    st.markdown("**Predicted Sentiment**")

                    if prediction == "positive":
                        st.success("POSITIVE — The text expresses a positive sentiment.")

                    elif prediction == "negative":
                        st.error("NEGATIVE — The text expresses a negative sentiment.")

                    else:
                        st.info("NEUTRAL — The text expresses a neutral sentiment.")


elif selected_page == "📁 Batch Prediction":

    show_title(
        "Batch Prediction",
        "Analyze multiple Indonesian texts from a CSV file."
    )

    st.divider()

    st.markdown(
        '<p class="section-title">Upload Your Dataset</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="body-text">Upload a CSV file containing Indonesian text. Select the column that contains the text you want to analyze.</p>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"],
        help="The CSV file must contain at least one text column."
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            if df.empty:
                st.warning("The uploaded CSV file is empty.")

            else:
                st.success(
                    f"File successfully uploaded: {len(df)} rows and {len(df.columns)} columns."
                )

                st.markdown("**Dataset Preview**")
                st.dataframe(df.head(10), use_container_width=True)

                text_column = st.selectbox(
                    "Select Text Column",
                    options=df.columns.tolist()
                )

                if st.button("Analyze All Texts", use_container_width=True):

                    valid_mask = (
                        df[text_column].notna()
                        & df[text_column].astype(str).str.strip().ne("")
                    )

                    if not valid_mask.any():
                        st.warning("No valid text was found in the selected column.")

                    else:
                        results = df.copy()
                        results["cleaned_text"] = ""
                        results["sentiment"] = "empty"

                        valid_texts = df.loc[
                            valid_mask, text_column
                        ].astype(str).tolist()

                        cleaned_texts = [
                            clean_text(text) for text in valid_texts
                        ]

                        usable_positions = [
                            position
                            for position, text in zip(
                                df.index[valid_mask],
                                cleaned_texts
                            )
                            if text
                        ]

                        usable_texts = [
                            text for text in cleaned_texts if text
                        ]

                        if usable_texts:
                            predictions = model.predict(usable_texts)

                            results.loc[
                                usable_positions, "cleaned_text"
                            ] = usable_texts

                            results.loc[
                                usable_positions, "sentiment"
                            ] = predictions

                        st.session_state.batch_results = results

                        st.success(
                            "Sentiment analysis completed successfully!"
                        )

        except Exception as e:
            st.error(f"Unable to process the CSV file: {e}")

    if st.session_state.batch_results is not None:

        results = st.session_state.batch_results

        st.divider()

        st.markdown(
            '<p class="section-title">Prediction Results</p>',
            unsafe_allow_html=True
        )

        total = len(results)
        counts = results["sentiment"].value_counts()

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            metric_card("Total Rows", f"{total:,}", "Uploaded records")

        with col2:
            metric_card(
                "Positive",
                f"{counts.get('positive', 0):,}",
                "Positive predictions"
            )

        with col3:
            metric_card(
                "Negative",
                f"{counts.get('negative', 0):,}",
                "Negative predictions"
            )

        with col4:
            metric_card(
                "Neutral",
                f"{counts.get('neutral', 0):,}",
                "Neutral predictions"
            )

        st.dataframe(results, use_container_width=True)

        csv_data = results.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            "Download Prediction Results",
            data=csv_data,
            file_name="socialpulse_predictions.csv",
            mime="text/csv",
            use_container_width=True
        )


elif selected_page == "📈 Sentiment Analytics":

    show_title(
        "Sentiment Analytics",
        "Explore sentiment distribution and prediction insights."
    )

    st.divider()

    if st.session_state.batch_results is None:

        st.markdown(
            '<p class="section-title">Analytics Overview</p>',
            unsafe_allow_html=True
        )

        st.info(
            "No prediction data available yet. Please upload a CSV file "
            "and run Batch Prediction first."
        )

        st.markdown(
            '<div class="about-card"><p class="body-text">'
            'Your sentiment analytics dashboard will automatically display '
            'statistics and visualizations after batch prediction is completed.'
            '</p></div>',
            unsafe_allow_html=True
        )

    else:

        results = st.session_state.batch_results

        sentiment_order = ["positive", "negative", "neutral"]

        counts = (
            results["sentiment"]
            .value_counts()
            .reindex(sentiment_order, fill_value=0)
        )

        total = int(counts.sum())

        if total == 0:
            st.warning("No valid predictions are available for analysis.")

        else:

            st.markdown(
                '<p class="section-title">Sentiment Overview</p>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<p class="body-text">A summary of sentiment predictions '
                'generated from your uploaded dataset.</p>',
                unsafe_allow_html=True
            )

            percentages = counts / total * 100

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                metric_card(
                    "Total Predictions",
                    f"{total:,}",
                    "Analyzed text records"
                )

            with col2:
                metric_card(
                    "Positive",
                    f"{counts['positive']:,}",
                    f"{percentages['positive']:.1f}% of total"
                )

            with col3:
                metric_card(
                    "Negative",
                    f"{counts['negative']:,}",
                    f"{percentages['negative']:.1f}% of total"
                )

            with col4:
                metric_card(
                    "Neutral",
                    f"{counts['neutral']:,}",
                    f"{percentages['neutral']:.1f}% of total"
                )

            st.write("")
            st.divider()

            st.markdown(
                '<p class="section-title">Sentiment Distribution</p>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("**Sentiment by Volume**")

                fig, ax = plt.subplots(figsize=(7, 5))

                bars = ax.bar(
                    ["Positive", "Negative", "Neutral"],
                    counts.values,
                    color=["#A7BE9A", "#E8AFC1", "#A9826D"],
                    width=0.55
                )

                ax.set_ylabel("Number of Predictions")
                ax.set_facecolor("#FFFEFC")
                fig.patch.set_facecolor("#FFFEFC")

                ax.spines["top"].set_visible(False)
                ax.spines["right"].set_visible(False)

                ax.grid(axis="y", alpha=0.2)
                ax.set_axisbelow(True)

                for bar in bars:
                    ax.text(
                        bar.get_x() + bar.get_width() / 2,
                        bar.get_height(),
                        f"{int(bar.get_height())}",
                        ha="center",
                        va="bottom",
                        fontweight="bold"
                    )

                st.pyplot(fig)
                plt.close(fig)

            with col2:

                st.markdown("**Sentiment Proportion**")

                fig, ax = plt.subplots(figsize=(7, 5))

                ax.pie(
                    counts.values,
                    labels=["Positive", "Negative", "Neutral"],
                    autopct="%1.1f%%",
                    startangle=90,
                    colors=["#A7BE9A", "#E8AFC1", "#A9826D"],
                    wedgeprops={
                        "edgecolor": "#FFFEFC",
                        "linewidth": 3
                    },
                    textprops={"fontsize": 10}
                )

                fig.patch.set_facecolor("#FFFEFC")

                st.pyplot(fig)
                plt.close(fig)

            st.write("")
            st.divider()

            st.markdown(
                '<p class="section-title">Sentiment Insights</p>',
                unsafe_allow_html=True
            )

            dominant = counts.idxmax()
            dominant_percentage = percentages[dominant]

            sentiment_descriptions = {
                "positive": "The dataset is dominated by positive sentiment.",
                "negative": "The dataset is dominated by negative sentiment.",
                "neutral": "The dataset is dominated by neutral sentiment."
            }

            with st.container(border=True):

                st.markdown("**Dominant Sentiment**")
                st.subheader(dominant.upper())

                st.write(
                    f"{int(counts[dominant]):,} records "
                    f"({dominant_percentage:.1f}% of all predictions)"
                )

                st.progress(float(dominant_percentage / 100))

                st.caption(sentiment_descriptions[dominant])

            st.write("")

            st.markdown("**Detailed Sentiment Statistics**")

            summary = pd.DataFrame({
                "Sentiment": ["Positive", "Negative", "Neutral"],
                "Total": [
                    int(counts["positive"]),
                    int(counts["negative"]),
                    int(counts["neutral"])
                ],
                "Percentage": [
                    f"{percentages['positive']:.2f}%",
                    f"{percentages['negative']:.2f}%",
                    f"{percentages['neutral']:.2f}%"
                ]
            })

            st.dataframe(
                summary,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Analytics Summary",
                data=summary.to_csv(index=False).encode("utf-8-sig"),
                file_name="socialpulse_analytics_summary.csv",
                mime="text/csv"
            )


st.divider()
st.caption("SocialPulse | Indonesian Social Media Sentiment Analysis")