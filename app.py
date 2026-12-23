import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Analytics", page_icon="📊", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #d6f0ff, #ffe0f0, #e6ccff); }
h1, h2, h3 { color: #6a1b9a !important; text-align: center; }
</style>
""", unsafe_allow_html=True)

st.title("💗 SALES ANALYTICS DASHBOARD 💙")
st.caption("Интернет-дүкеннің сатылымдарын талдау ✨")

# ========== ТАПСЫРМА 1. CSV жүктеу ==========
st.header("📂 Тапсырма 1. CSV файлды жүктеу")
file = st.file_uploader("CSV жүкте", type="csv")

if file is not None:
    df = pd.read_csv(file)
    df["revenue"] = df["quantity"] * df["price"]

    st.success("✅ Файл сәтті жүктелді!")
    st.write("**Файлдағы барлық ақпарат:**")
    st.dataframe(df, use_container_width=True)

    # ========== ТАПСЫРМА 11, 12. СҮЗГІ ==========
    st.sidebar.header("🔎 Фильтр")
    cities = st.sidebar.multiselect("11. Қала бойынша сүзгі", df["city"].unique(), default=df["city"].unique())
    cats = st.sidebar.multiselect("12. Санат бойынша сүзгі", df["category"].unique(), default=df["category"].unique())
    df_f = df[df["city"].isin(cities)]
    df_f = df_f[df_f["category"].isin(cats)]

    # ========== ТАПСЫРМА 18. 4 KPI ==========
    st.header("📊 Тапсырма 18. KPI көрсеткіштер")
    c1, c2, c3, c4 = st.columns(4)
    # Тапсырма 13 осы жерде
    c1.metric("13. Жалпы табыс", f"{df_f['revenue'].sum():,.0f} ₸")
    c2.metric("Сатылған тауар", f"{df_f['quantity'].sum():,.0f}")
    c3.metric("Тапсырыс саны", len(df_f))
    c4.metric("Орташа чек", f"{df_f['revenue'].mean():,.0f} ₸")

    st.divider()

    # ========== ТАПСЫРМА 2 ==========
    st.header("📋 Тапсырма 2. Кестенің алғашқы 10 жолы")
    st.dataframe(df_f.head(10), use_container_width=True)

    # ========== ТАПСЫРМА 3 ==========
    st.header("📋 Тапсырма 3. Барлық бағандардың атаулары")
    st.write(list(df_f.columns))
    st.write(f"Барлығы: {len(df_f.columns)} баған")

    # ========== ТАПСЫРМА 4 ==========
    st.header("📋 Тапсырма 4. Деректердің жалпы саны")
    st.metric("Жалпы жол саны", len(df_f))

    # ========== ТАПСЫРМА 5 ==========
    st.header("📋 Тапсырма 5. Тауарлардың жалпы саны")
    st.metric("Тауарлардың жалпы саны", f"{df_f['quantity'].sum():,.0f} дана")

    # ========== ТАПСЫРМА 6 ==========
    st.header("💰 Тапсырма 6. Ең қымбат тауар")
    max_row = df_f.loc[df_f["price"].idxmax()]
    st.success(f"Ең қымбат тауар: **{max_row['product']}** — {max_row['price']:,.0f} ₸ | Қала: {max_row['city']} | Санат: {max_row['category']}")
    st.dataframe(df_f.sort_values(by="price", ascending=False).head(1))

    # ========== ТАПСЫРМА 7 ==========
    st.header("💰 Тапсырма 7. Ең арзан тауар")
    min_row = df_f.loc[df_f["price"].idxmin()]
    st.info(f"Ең арзан тауар: **{min_row['product']}** — {min_row['price']:,.0f} ₸ | Қала: {min_row['city']} | Санат: {min_row['category']}")
    st.dataframe(df_f.sort_values(by="price", ascending=True).head(1))

    # ========== ТАПСЫРМА 8 ==========
    st.header("💰 Тапсырма 8. Тауарлардың орташа бағасы")
    st.metric("Орташа баға", f"{df_f['price'].mean():,.0f} ₸")

    # ========== ТАПСЫРМА 9 ==========
    st.header("💎 Тапсырма 9. Бағасы 50 000 ₸-ден жоғары тауарлар")
    expensive = df_f[df_f["price"] > 50000]
    st.write(f"Табылды: {len(expensive)} тауар")
    st.dataframe(expensive, use_container_width=True)

    # ========== ТАПСЫРМА 10 ==========
    st.header("🔽 Тапсырма 10. Баға бойынша кему ретімен сұрыптау")
    st.dataframe(df_f.sort_values(by="price", ascending=False), use_container_width=True)

    # ========== ТАПСЫРМА 11, 12 қайта көрсету ==========
    st.header("🏙️ Тапсырма 11. Қала бойынша сүзгі нәтижесі")
    st.write("Таңдалған қалалар:", cities)
    st.dataframe(df_f, use_container_width=True)

    st.header("🎀 Тапсырма 12. Санат бойынша сүзгі нәтижесі")
    st.write("Таңдалған санаттар:", cats)
    st.dataframe(df_f, use_container_width=True)

    # ========== ТАПСЫРМА 13 ==========
    st.header("💵 Тапсырма 13. Жалпы табыс - st.metric()")
    st.metric("Жалпы табыс", f"{df_f['revenue'].sum():,.0f} ₸")

    # ========== ТАПСЫРМА 14 ==========
    st.header("🏙️ Тапсырма 14. Қалалар бойынша сатылым диаграммасы")
    city_data = df_f.groupby("city")["revenue"].sum().reset_index()
    fig_city = px.bar(city_data, x="city", y="revenue", color="city", title="Қалалар бойынша табыс")
    st.plotly_chart(fig_city, use_container_width=True)
    st.dataframe(city_data)

    # ========== ТАПСЫРМА 15 ==========
    st.header("🎀 Тапсырма 15. Санаттар бойынша дөңгелек диаграмма")
    cat_data = df_f.groupby("category")["revenue"].sum().reset_index()
    fig_cat = px.pie(cat_data, names="category", values="revenue", hole=0.4, title="Санаттар бойынша үлес")
    st.plotly_chart(fig_cat, use_container_width=True)
    st.dataframe(cat_data)

    # ========== ТАПСЫРМА 16 ==========
    st.header("📈 Тапсырма 16. Күндер бойынша сатылым динамикасы")
    day_data = df_f.groupby("date")["revenue"].sum().reset_index()
    fig_day = px.line(day_data, x="date", y="revenue", markers=True, title="Күндер бойынша динамика")
    st.plotly_chart(fig_day, use_container_width=True)
    st.dataframe(day_data)

    # ========== ТАПСЫРМА 17 ==========
    st.header("🏆 Тапсырма 17. Ең көп сатылған тауар")
    top_qty = df_f.groupby("product")["quantity"].sum().sort_values(ascending=False)
    st.success(f"Ең көп сатылған тауар: **{top_qty.index[0]}** — {top_qty.iloc[0]} дана")
    st.dataframe(top_qty.reset_index().rename(columns={"quantity": "Сатылған саны"}))
    fig_top = px.bar(top_qty.head(5).reset_index(), x="quantity", y="product", orientation="h", color="product", title="Топ-5 тауар")
    st.plotly_chart(fig_top, use_container_width=True)

    # ========== ТАПСЫРМА 18 қайта ==========
    st.header("📊 Тапсырма 18. Dashboard-та 4 KPI")
    st.write("Жоғарыда 4 KPI тұр: Жалпы табыс, Сатылған тауар, Тапсырыс саны, Орташа чек")

    # ========== ТАПСЫРМА 19 ==========
    st.header("🎨 Тапсырма 19. Дизайн")
    st.write("✅ Тақырып: SALES ANALYTICS DASHBOARD")
    st.write("✅ Түстер: Күлгін + қызғылт + көк градиент фон")
    st.write("✅ Бағандар: 4 бағанды KPI, 2 бағанды диаграмма")
    st.write("✅ Диаграммалар: Pie, Bar, Line")

    # ========== ТАПСЫРМА 20 ==========
    st.header("⬇️ Тапсырма 20. Нәтижені CSV ретінде жүктеу")
    st.download_button(
        "⬇️ CSV жүктеу",
        df_f.to_csv(index=False),
        "result.csv",
        mime="text/csv"
    )

    # ===== БОНУС: Жаңа тауар қосу =====
    st.header("➕ БОНУС: Жаңа тауар қосу")
    with st.form("new_product"):
        p_name = st.text_input("Тауар аты")
        p_cat = st.selectbox("Санат", ["Электроника", "Киім", "Азық-түлік", "Косметика", "Спорт"])
        p_city = st.selectbox("Қала", ["Алматы", "Астана", "Шымкент", "Ақтөбе"])
        p_qty = st.number_input("Саны", min_value=1, value=1)
        p_price = st.number_input("Бағасы", min_value=0, value=1000)
        p_date = st.date_input("Күні")
        if st.form_submit_button("Қосу"):
            st.success(f"✅ {p_name} қосылды! Бағасы: {p_price} ₸, Саны: {p_qty}")

else:
    st.info("CSV файлын жүктеңіз")
