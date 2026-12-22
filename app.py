import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales Analytics",
    page_icon="📊",
    layout="wide"
)

# --- 💗💙 ФОН: ашық көк + розовый ---
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #d6f0ff 0%, #ffe0f0 50%, #e6ccff 100%);
}
h1, h2, h3 { color: #6a1b9a !important; text-align: center; }
div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 20px;
    box-shadow: 0 4px 15px rgba(255,105,180,0.3);
    border: 2px solid #ffb6d9;
}
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffe0f0, #d6f0ff) !important;
}
</style>
""", unsafe_allow_html=True)

st.title("💗 SALES ANALYTICS DASHBOARD 💙")
st.caption("Интернет-дүкеннің сатылымдарын аналитикалық талдау ✨")
st.divider()

uploaded_file = st.file_uploader(
    "📂 CSV файлын жүктеңіз",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    required_columns = [
        "date", "product", "category",
        "city", "quantity", "price"
    ]
    if not all(col in df.columns for col in required_columns):
        st.error("CSV файлында қажетті бағандар жоқ!")
        st.stop()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=required_columns)
    df = df[(df["quantity"] >= 0) & (df["price"] >= 0)].copy()

    if df.empty:
        st.warning("Талдауға жарамды деректер жоқ!")
        st.stop()

    df["revenue"] = df["quantity"] * df["price"]

    st.sidebar.header("🔎 Сүзгі параметрлері")
    cities = st.sidebar.multiselect(
        "Қаланы таңдаңыз",
        df["city"].unique(),
        default=df["city"].unique()
    )
    categories = st.sidebar.multiselect(
        "Санатты таңдаңыз",
        df["category"].unique(),
        default=df["category"].unique()
    )
    filtered_df = df[
        (df["city"].isin(cities)) &
        (df["category"].isin(categories))
    ]

    if filtered_df.empty:
        st.warning("Таңдалған сүзгілер бойынша дерек жоқ!")
        st.stop()

    total_revenue = filtered_df["revenue"].sum()
    total_quantity = filtered_df["quantity"].sum()
    total_orders = len(filtered_df)
    average_revenue = filtered_df["revenue"].mean()

    st.subheader("📈 Негізгі көрсеткіштер")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Жалпы табыс", f"{total_revenue:,.0f} ₸")
    col2.metric("Сатылған тауар", f"{total_quantity:,.0f}")
    col3.metric("Тапсырыс саны", total_orders)
    col4.metric("Орташа сатылым", f"{average_revenue:,.0f} ₸")
    st.divider()

    st.subheader("📊 Сатылым аналитикасы")
    left, right = st.columns(2)
    with left:
        category_data = filtered_df.groupby("category")["revenue"].sum().reset_index()
        fig1 = px.pie(category_data, names="category", values="revenue", title="Санаттар бойынша табыс", hole=0.4, color_discrete_sequence=px.colors.qualitative.P
