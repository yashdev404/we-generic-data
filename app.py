
import os
from urllib.parse import quote_plus

import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

st.set_page_config(
    page_title="We Generic Data | Product Intelligence",
    page_icon="📊",
    layout="wide",
)

# THEME SETTINGS

st.sidebar.title("Display Settings")

selected_theme = st.sidebar.radio(
    "Choose appearance",
    ["Light", "Dark"],
    horizontal=True,
)

if selected_theme == "Dark":
    colors = {
        "background": "#111827",
        "surface": "#1F2937",
        "text": "#F9FAFB",
        "muted": "#CBD5E1",
        "border": "#374151",
        "accent": "#5EEAD4",
        "chart_grid": "#374151",
        "input": "#273449",
    }
    chart_template = "plotly_dark"
    table_theme = "dark"

else:
    colors = {
        "background": "#F4F7F8",
        "surface": "#FFFFFF",
        "text": "#172B3A",
        "muted": "#526575",
        "border": "#DCE5E8",
        "accent": "#328477",
        "chart_grid": "#E4EAED",
        "input": "#FFFFFF",
    }
    chart_template = "plotly_white"
    table_theme = "light"


# GLOBAL DESIGN


st.markdown(f"""
<style>
    :root {{
        color-scheme: {"dark" if selected_theme == "Dark" else "light"};
    }}

    .stApp {{
        background-color: {colors["background"]};
        color: {colors["text"]};
    }}

    .block-container {{
        max-width: 1440px;
        padding: 2.5rem 2rem 3rem;
    }}

    h1, h2, h3, h4, p, label {{
        color: {colors["text"]} !important;
    }}

    .eyebrow {{
        color: {colors["accent"]} !important;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 2px;
        margin: 0 0 12px 0;
        line-height: 1.8;
    }}

    .subtitle {{
        color: {colors["muted"]} !important;
        font-size: 15px;
        margin-bottom: 28px;
    }}

    /* KPI CARDS */
    div[data-testid="stMetric"] {{
        background-color: {colors["surface"]};
        border: 1px solid {colors["border"]};
        border-radius: 14px;
        padding: 22px 20px;
        min-height: 125px;
    }}

    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricLabel"] p {{
        color: {colors["muted"]} !important;
        font-size: 14px !important;
        font-weight: 600 !important;
    }}

    div[data-testid="stMetricValue"] {{
        color: {colors["text"]} !important;
        font-size: 32px !important;
        font-weight: 700 !important;
    }}

    /* CHART CONTAINERS */
    div[data-testid="stPlotlyChart"] {{
        background-color: {colors["surface"]};
        border: 1px solid {colors["border"]};
        border-radius: 14px;
        padding: 12px;
        overflow: hidden;
    }}

    /* INPUT FIELDS */
    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input {{
        background-color: {colors["input"]} !important;
        color: {colors["text"]} !important;
        border-color: {colors["border"]} !important;
    }}

    div[data-testid="stTextInput"] input::placeholder {{
        color: {colors["muted"]} !important;
        opacity: 0.8;
    }}

    /* SELECT BOXES */
    div[data-baseweb="select"] > div {{
        background-color: {colors["input"]} !important;
        border-color: {colors["border"]} !important;
    }}

    /* SIDEBAR */
    section[data-testid="stSidebar"] {{
        background-color: {colors["surface"]};
    }}

    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2 {{
        color: {colors["text"]} !important;
    }}

    /* DATA TABLE */
    div[data-testid="stDataFrame"] {{
        border: 1px solid {colors["border"]};
        border-radius: 12px;
        overflow: hidden;
    }}

    /* DOWNLOAD BUTTON */
    .stDownloadButton button {{
        background-color: {colors["accent"]};
        color: #FFFFFF !important;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
        font-weight: 600;
    }}

    .stDownloadButton button:hover {{
        opacity: 0.85;
        border: none;
        color: #FFFFFF !important;
    }}

    /* DIVIDERS */
    hr {{
        border-color: {colors["border"]};
        margin: 2rem 0;
    }}

       /* CAPTIONS */
    div[data-testid="stCaptionContainer"] p {{
        color: {colors["muted"]} !important;
    }}

    /* STREAMLIT TOP HEADER */
    header[data-testid="stHeader"] {{
        background-color: {colors["background"]} !important;
        border-bottom: 1px solid {colors["border"]};
    }}

    header[data-testid="stHeader"] button {{
        color: {colors["text"]} !important;
    }}
</style>
""", unsafe_allow_html=True)


# DATABASE CONNECTION

@st.cache_resource
def create_database_engine():
    password = os.getenv("DB_PASSWORD")

    if not password:
        raise ValueError("DB_PASSWORD is missing from .env")

    database_url = (
        f"postgresql+psycopg2://postgres:{quote_plus(password)}"
        "@localhost:5433/we_generic_data"
    )

    return create_engine(database_url)


@st.cache_data(ttl=60)
def load_product_data():
    query = text("""
        SELECT
            product_name,
            product_category,
            product_brand,
            product_price,
            product_rating,
            product_reviews_count
        FROM products
    """)

    with create_database_engine().connect() as connection:
        return pd.read_sql(query, connection)


# HELPER FUNCTIONS

def shorten_category(category):
    parts = str(category).split(" > ")
    return " / ".join(parts[-2:])



def apply_chart_theme(chart, height=430):
    chart.update_layout(
        template=chart_template,
        paper_bgcolor=colors["surface"],
        plot_bgcolor=colors["surface"],
        font=dict(
            color=colors["text"],
            family="Arial, sans-serif",
            size=13,
        ),
        height=height,
        margin=dict(l=15, r=20, t=25, b=25),
        xaxis=dict(
            gridcolor=colors["chart_grid"],
            zerolinecolor=colors["border"],
            tickfont=dict(color=colors["text"], size=12),
            title_font=dict(color=colors["text"]),
        ),
        yaxis=dict(
            gridcolor=colors["chart_grid"],
            zerolinecolor=colors["border"],
            tickfont=dict(color=colors["text"], size=12),
            title_font=dict(color=colors["text"]),
        ),
    )

    return chart


# DASHBOARD HEADER

st.markdown(
    '<div class="eyebrow">PRODUCT INTELLIGENCE PLATFORM</div>',
    unsafe_allow_html=True,
)

st.title("We Generic Data")

st.markdown(
    '<p class="subtitle">A clear view of product catalogue performance, '
    'pricing and customer ratings.</p>',
    unsafe_allow_html=True,
)


# MAIN DASHBOARD

try:
    products = load_product_data()

    # SIDEBAR FILTERS

    st.sidebar.divider()
    st.sidebar.title("Explore Catalogue")

    categories = sorted(
        products["product_category"].dropna().unique()
    )

    brands = sorted(
        products["product_brand"].dropna().unique()
    )

    selected_categories = st.sidebar.multiselect(
        "Product categories",
        categories,
    )

    selected_brands = st.sidebar.multiselect(
        "Brands",
        brands,
    )

    price_values = products["product_price"].dropna()

    maximum_price = (
        float(price_values.max())
        if not price_values.empty
        else 100.0
    )

    price_range = st.sidebar.slider(
        "Price range (USD)",
        min_value=0.0,
        max_value=maximum_price,
        value=(0.0, maximum_price),
    )

    # -------------------------------------------------
    # FILTER DATA
    # -------------------------------------------------

    filtered_products = products.copy()

    if selected_categories:
        filtered_products = filtered_products[
            filtered_products["product_category"].isin(
                selected_categories
            )
        ]

    if selected_brands:
        filtered_products = filtered_products[
            filtered_products["product_brand"].isin(
                selected_brands
            )
        ]

    # Preserve products with missing prices when the
    # user has not narrowed the price range.
    if price_range != (0.0, maximum_price):
        filtered_products = filtered_products[
            filtered_products["product_price"].between(
                price_range[0],
                price_range[1],
            )
        ]

    # KPI METRICS

    total_products = len(filtered_products)

    average_price = filtered_products[
        "product_price"
    ].mean()

    average_rating = filtered_products[
        "product_rating"
    ].mean()

    unrated_products = filtered_products[
        "product_rating"
    ].isna().sum()

    st.markdown("### Catalogue Overview")

    metric_columns = st.columns(4)

    metric_columns[0].metric(
        "Total Products",
        f"{total_products:,}",
    )

    metric_columns[1].metric(
        "Average Price",
        f"${average_price:,.2f}"
        if pd.notna(average_price)
        else "N/A",
    )

    metric_columns[2].metric(
        "Average Rating",
        f"{average_rating:.2f} / 5"
        if pd.notna(average_rating)
        else "N/A",
    )

    metric_columns[3].metric(
        "Unrated Products",
        f"{unrated_products:,}",
    )

    st.caption(
        "Metrics update automatically when you change the filters."
    )

    st.divider()

    # CATEGORY DISTRIBUTION

    left_column, right_column = st.columns(2)

    with left_column:
        st.subheader("Category Distribution")

        category_counts = (
            filtered_products["product_category"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        category_counts.columns = [
            "Category",
            "Products",
        ]

        category_counts["Category"] = (
            category_counts["Category"].apply(shorten_category)
        )

        category_chart = px.bar(
            category_counts.sort_values("Products"),
            x="Products",
            y="Category",
            orientation="h",
            text="Products",
            labels={
                "Products": "Number of products",
            },
        )

        category_chart.update_traces(
            marker_color=colors["accent"],
            textposition="inside",
        )

        category_chart = apply_chart_theme(
            category_chart,
            height=430,
        )

        category_chart.update_layout(
            yaxis_title="",
            xaxis_title="Products",
        )

        st.plotly_chart(
            category_chart,
            width="stretch",
        )

    # PRICE DISTRIBUTION

    with right_column:
        st.subheader("Price Distribution")

        price_data = filtered_products.dropna(
            subset=["product_price"]
        )

        price_chart = px.histogram(
            price_data,
            x="product_price",
            nbins=30,
            labels={
                "product_price": "Price (USD)",
            },
        )

        price_chart.update_traces(
            marker_color="#E5A45B",
        )

        price_chart = apply_chart_theme(
            price_chart,
            height=430,
        )

        price_chart.update_layout(
            yaxis_title="Number of products",
            xaxis_title="Price (USD)",
        )

        st.plotly_chart(
            price_chart,
            width="stretch",
        )

    st.divider()

    # CUSTOMER RATING ANALYSIS

    st.subheader("Customer Rating Analysis")

    rating_data = (
        filtered_products.dropna(
            subset=["product_rating"]
        )
        .groupby(
            "product_category",
            as_index=False,
        )["product_rating"]
        .mean()
        .sort_values(
            "product_rating",
            ascending=False,
        )
        .head(10)
    )

    rating_data["Category"] = (
        rating_data["product_category"].apply(shorten_category)
    )

    rating_chart = px.bar(
        rating_data.sort_values("product_rating"),
        x="product_rating",
        y="Category",
        orientation="h",
        labels={
            "product_rating": "Average rating",
            "Category": "Category",
        },
    )

    rating_chart.update_traces(
        marker_color="#5689B8",
    )

    rating_chart = apply_chart_theme(
        rating_chart,
        height=430,
    )

    rating_chart.update_layout(
    xaxis=dict(
        range=[0, 5],
        gridcolor=colors["chart_grid"],
        zerolinecolor=colors["border"],
        tickfont=dict(color=colors["text"], size=12),
        title_font=dict(color=colors["text"]),
    ),
    yaxis=dict(
        gridcolor=colors["chart_grid"],
        zerolinecolor=colors["border"],
        tickfont=dict(color=colors["text"], size=12),
        title_font=dict(color=colors["text"]),
    ),
)
    st.plotly_chart(
        rating_chart,
        width="stretch",
    )

    st.divider()

    # PRODUCT EXPLORER

    st.subheader("Product Explorer")

    search_term = st.text_input(
        "Search products",
        placeholder="Enter a product name or brand...",
    )

    if search_term:
        matching_products = (
            filtered_products["product_name"].str.contains(
                search_term,
                case=False,
                na=False,
            )
            |
            filtered_products["product_brand"].str.contains(
                search_term,
                case=False,
                na=False,
            )
        )

        filtered_products = filtered_products[
            matching_products
        ]

    st.caption(
        f"Showing {len(filtered_products):,} products"
    )
    st.dataframe(
    filtered_products,
    width="stretch",
    hide_index=True,
    height=420,
   ) 

    # EXPORT

    st.download_button(
        label="Download filtered catalogue",
        data=filtered_products.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="filtered_products.csv",
        mime="text/csv",
        width="content",
    )

    st.divider()

    st.caption(
        "We Generic Data | Python • PostgreSQL • Streamlit • Plotly"
    )


except Exception as error:
    st.error(f"Dashboard error: {error}")

    st.info(
        "Check that PostgreSQL is running on port 5433 "
        "and your .env credentials are configured."
    )
