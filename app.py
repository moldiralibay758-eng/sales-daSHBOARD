import streamlit as st
import pandas as pd
import plotly.express as px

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

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🎀 Санаттар бойынша үлес")
        cat_data = df.groupby("category")
        cat_data = cat_data["revenue"].sum()
        cat_data = cat_data.reset_index()
        fig1 = px.pie(
            cat_data,
            names="category",
            values="revenue",
            hole=0.4
        )
        st.plotly_chart(fig1)

    with col2:
        st.subheader("🏙️ Қалалар бойынша табыс")
        city_data = df.groupby("city")
        city_data = city_data["revenue"].sum()
        city_data = city_data.reset_index()
        fig2 = px.bar(
            city_data,
            x="city",
            y="revenue",
            color="city"
        )
        st.plotly_chart(fig2)

    st.subheader("📈 Күндер бойынша динамика")
    day_data = df.groupby("date")
    day_data = day_data["revenue"].sum()
    day_data = day_data.reset_index()
    fig3 = px.line(
        day_data,
        x="date",
        y="revenue",
        markers=True
    )
    st.plotly_chart(fig3)

    st.subheader("🏆 Топ-5 тауар")
    top_data = df.groupby("product")
    top_data = top_data["quantity"].sum()
    top_data = top_data.sort_values(ascending=False)
    top_data = top_data.head(5)
    top_data = top_data.reset_index()
    fig4 = px.bar(
        top_data,
        x="quantity",
        y="product",
        orientation="h",
        color="product"
    )
    st.plotly_chart(fig4)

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
