import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Sales Analytics",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #d6f0ff, #ffe0f0, #e6ccff);
}
h1, h2, h3 {
    color: #6a1b9a !important;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.title("💗 SALES ANALYTICS DASHBOARD 💙")
st.caption("Интернет-дүкеннің сатылымдарын талдау ✨")

file = st.file_uploader("📂 CSV жүкте", type="csv")

if file is not None:
    df = pd.read_csv(file)
    df["revenue"] = df["quantity"] * df["price"]

    st.sidebar.header("🔎 Фильтр")
    cities = st.sidebar.multiselect(
        "Қала",
        df["city"].unique(),
        default=df["city"].unique()
    )
    cats = st.sidebar.multiselect(
        "Санат",
        df["category"].unique(),
        default=df["category"].unique()
    )

    df = df[df["city"].isin(cities)]
    df = df[df["category"].isin(cats)]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Жалпы табыс", f"{df['revenue'].sum():,.0f} ₸")
    c2.metric("Сатылған тауар", f"{df['quantity'].sum():,.0f}")
    c3.metric("Тапсырыс саны", len(df))
    c4.metric("Орташа чек", f"{df['revenue'].mean():,.0f} ₸")

    st.divider()

    st.subheader("🏙️ Қалалар бойынша табыс")
    city_data = df.groupby("city")["revenue"].sum()
    st.bar_chart(city_data)

    st.subheader("🎀 Санаттар бойынша табыс")
    cat_data = df.groupby("category")["revenue"].sum()
    st.bar_chart(cat_data)

    st.subheader("📈 Күндер бойынша динамика")
    day_data = df.groupby("date")["revenue"].sum()
    st.line_chart(day_data)

    st.subheader("🏆 Топ тауарлар")
    top_data = df.groupby("product")["quantity"].sum()
    top_data = top_data.sort_values(ascending=False).head(5)
    st.bar_chart(top_data)

    st.subheader("📊 Қала + Санат кестесі")
    pivot = df.pivot_table(
        index="city",
        columns="category",
        values="revenue",
        aggfunc="sum",
        fill_value=0
    )
    st.dataframe(pivot, use_container_width=True)

    st.subheader("📋 Барлық деректер")
    st.dataframe(df, use_container_width=True)

    st.download_button(
        "⬇️ CSV жүктеу",
        df.to_csv(index=False),
        "result.csv"
    )
else:
    st.info("CSV файлын жүктеңіз")
