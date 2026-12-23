import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Analytics", page_icon="📊", layout="wide")

# --- САНДАР ҚАРА БОЛУЫ ҮШІН ---
st.markdown("""
<style>
.stApp { background: #FFFFFF !important; }
h1 { color: #000000 !important; text-align: center; font-size: 40px !important; }
h2, h3 { color: #000000 !important; }
p, div, span, label { color: #000000 !important; }
[data-testid="stMetricValue"] { color: #000000 !important; font-size: 32px !important; font-weight: bold !important; }
[data-testid="stMetricLabel"] { color: #000000 !important; font-size: 18px !important; font-weight: bold !important; }
[data-testid="stMetric"] { background: #F2F2F2 !important; border: 2px solid #000000 !important; border-radius: 10px !important; padding: 15px !important; }
.stDataFrame { border: 2px solid #000000 !important; }
</style>
""", unsafe_allow_html=True)

st.title("SALES ANALYTICS DASHBOARD")
st.markdown("<h3 style='text-align:center; color:black;'>Интернет-дүкеннің сатылымдарын талдау</h3>", unsafe_allow_html=True)

file = st.file_uploader("CSV жүкте", type="csv")

if file is not None:
    df = pd.read_csv(file)
    df["revenue"] = df["quantity"] * df["price"]

    # Фильтр
    st.sidebar.header("Фильтр")
    cities = st.sidebar.multiselect("11. Қала бойынша сүзгі", df["city"].unique(), default=df["city"].unique())
    cats = st.sidebar.multiselect("12. Санат бойынша сүзгі", df["category"].unique(), default=df["category"].unique())
    df_f = df[df["city"].isin(cities)]
    df_f = df_f[df_f["category"].isin(cats)]

    # ===== ТАПСЫРМА 18 + 13. KPI =====
    st.header("Тапсырма 18. KPI көрсеткіштер")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("13. Жалпы табыс", f"{df_f['revenue'].sum():,.0f} тг")
    c2.metric("Сатылған тауар", f"{df_f['quantity'].sum():,.0f} дана")
    c3.metric("Тапсырыс саны", f"{len(df_f)}")
    c4.metric("Орташа чек", f"{df_f['revenue'].mean():,.0f} тг")

    st.divider()

    # ===== ТАПСЫРМА 1 =====
    st.header("Тапсырма 1. CSV файлдағы барлық ақпарат")
    st.write(f"Файлда барлығы **{len(df_f)} жол** және **{len(df_f.columns)} баған** бар.")
    st.dataframe(df_f, use_container_width=True)

    # ===== ТАПСЫРМА 2 =====
    st.header("Тапсырма 2. Кестенің алғашқы 10 жолы")
    st.write("Алғашқы 10 жол төменде көрсетілген:")
    st.dataframe(df_f.head(10), use_container_width=True)

    # ===== ТАПСЫРМА 3 =====
    st.header("Тапсырма 3. Барлық бағандардың атаулары")
    cols = list(df_f.columns)
    for i, col in enumerate(cols, 1):
        st.write(f"{i}. {col}")
    st.success(f"Барлығы: {len(cols)} баған")

    # ===== ТАПСЫРМА 4 - ПУСТОЙ ЕМЕС, ТОЛЫҚ =====
    st.header("Тапсырма 4. Деректердің жалпы саны")
    st.metric("Жалпы жол саны", f"{len(df_f)}")
    st.write(f"Түсініктеме: Кестеде **{len(df_f)}** тапсырыс бар. Бұл — барлық сатылымдардың саны.")
    st.write(f"Мысалы: 1-жол = 1 тапсырыс, {len(df_f)}-жол = {len(df_f)}-ші тапсырыс.")
    st.dataframe(pd.DataFrame({"Көрсеткіш": ["Жалпы жол саны"], "Мәні": [len(df_f)]}), use_container_width=True)

    # ===== ТАПСЫРМА 5 - ПУСТОЙ ЕМЕС, ТОЛЫҚ =====
    st.header("Тапсырма 5. Тауарлардың жалпы саны")
    total_qty = int(df_f['quantity'].sum())
    st.metric("Тауарлардың жалпы саны", f"{total_qty} дана")
    st.write(f"Түсініктеме: Барлық тапсырыстардағы тауарлардың санын қосқанда **{total_qty} дана** шықты.")
    st.write(f"Формула: quantity бағанының қосындысы = {total_qty}")
    qty_by_product = df_f.groupby("product")["quantity"].sum().reset_index()
    st.write("Әр тауар бойынша саны:")
    st.dataframe(qty_by_product, use_container_width=True)

    # ===== ТАПСЫРМА 6 =====
    st.header("Тапсырма 6. Ең қымбат тауар")
    max_row = df_f.loc[df_f["price"].idxmax()]
    st.metric("Ең қымбат баға", f"{max_row['price']:,.0f} тг")
    st.write(f"Тауар аты: **{max_row['product']}**")
    st.write(f"Бағасы: **{max_row['price']:,.0f} тг**")
    st.write(f"Қаласы: **{max_row['city']}**, Санаты: **{max_row['category']}**, Саны: **{max_row['quantity']}**")
    st.dataframe(df_f[df_f["price"] == df_f["price"].max()], use_container_width=True)

    # ===== ТАПСЫРМА 7 =====
    st.header("Тапсырма 7. Ең арзан тауар")
    min_row = df_f.loc[df_f["price"].idxmin()]
    st.metric("Ең арзан баға", f"{min_row['price']:,.0f} тг")
    st.write(f"Тауар аты: **{min_row['product']}**")
    st.write(f"Бағасы: **{min_row['price']:,.0f} тг**")
    st.write(f"Қаласы: **{min_row['city']}**, Санаты: **{min_row['category']}**, Саны: **{min_row['quantity']}**")
    st.dataframe(df_f[df_f["price"] == df_f["price"].min()], use_container_width=True)

    # ===== ТАПСЫРМА 8 =====
    st.header("Тапсырма 8. Тауарлардың орташа бағасы")
    avg_price = df_f['price'].mean()
    st.metric("Орташа баға", f"{avg_price:,.0f} тг")
    st.write(f"Формула: Барлық бағалардың қосындысы / тауар саны = {avg_price:,.0f} тг")

    # ===== ТАПСЫРМА 9 =====
    st.header("Тапсырма 9. Бағасы 50 000 тг-ден жоғары тауарлар")
    expensive = df_f[df_f["price"] > 50000]
    st.metric("Табылған тауар саны", f"{len(expensive)}")
    if len(expensive) == 0:
        st.write("50 000 тг-ден жоғары тауар жоқ.")
    else:
        st.dataframe(expensive, use_container_width=True)

    # ===== ТАПСЫРМА 10 =====
    st.header("Тапсырма 10. Баға бойынша кему ретімен сұрыптау")
    st.write("Ең қымбаттан ең арзанға қарай:")
    st.dataframe(df_f.sort_values(by="price", ascending=False), use_container_width=True)

    # ===== ТАПСЫРМА 11-12 =====
    st.header("Тапсырма 11. Қала бойынша сүзгі")
    st.write(f"Таңдалған қалалар: {', '.join(cities) if len(cities)>0 else 'Ешқайсысы таңдалмады'}")
    st.write(f"Сүзгіден кейін қалған жол: {len(df_f)}")

    st.header("Тапсырма 12. Санат бойынша сүзгі")
    st.write(f"Таңдалған санаттар: {', '.join(cats) if len(cats)>0 else 'Ешқайсысы таңдалмады'}")
    st.write(f"Сүзгіден кейін қалған жол: {len(df_f)}")

    # ===== ТАПСЫРМА 13 =====
    st.header("Тапсырма 13. Жалпы табыс - st.metric()")
    st.metric("Жалпы табыс", f"{df_f['revenue'].sum():,.0f} тг")
    st.write(f"Формула: quantity * price = revenue, барлығының қосындысы = {df_f['revenue'].sum():,.0f} тг")

    # ===== ТАПСЫРМА 14 =====
    st.header("Тапсырма 14. Қалалар бойынша сатылым диаграммасы")
    city_data = df_f.groupby("city")["revenue"].sum().reset_index()
    fig_city = px.bar(city_data, x="city", y="revenue", color="city", title="Қалалар бойынша табыс")
    fig_city.update_layout(font=dict(color="black", size=16), title_font=dict(color="black"))
    st.plotly_chart(fig_city, use_container_width=True)
    st.dataframe(city_data, use_container_width=True)

    # ===== ТАПСЫРМА 15 =====
    st.header("Тапсырма 15. Санаттар бойынша дөңгелек диаграмма")
    cat_data = df_f.groupby("category")["revenue"].sum().reset_index()
    fig_cat = px.pie(cat_data, names="category", values="revenue", hole=0.4, title="Санаттар бойынша үлес")
    fig_cat.update_layout(font=dict(color="black", size=16), title_font=dict(color="black"))
    st.plotly_chart(fig_cat, use_container_width=True)
    st.dataframe(cat_data, use_container_width=True)

    # ===== ТАПСЫРМА 16 =====
    st.header("Тапсырма 16. Күндер бойынша сатылым динамикасы")
    day_data = df_f.groupby("date")["revenue"].sum().reset_index()
    fig_day = px.line(day_data, x="date", y="revenue", markers=True, title="Күндер бойынша динамика")
    fig_day.update_layout(font=dict(color="black", size=16), title_font=dict(color="black"))
    st.plotly_chart(fig_day, use_container_width=True)
    st.dataframe(day_data, use_container_width=True)

    # ===== ТАПСЫРМА 17 =====
    st.header("Тапсырма 17. Ең көп сатылған тауар")
    top_qty = df_f.groupby("product")["quantity"].sum().sort_values(ascending=False)
    st.metric("Ең көп сатылған тауар", top_qty.index[0])
    st.write(f"Сатылған саны: **{top_qty.iloc[0]} дана**")
    st.dataframe(top_qty.reset_index().rename(columns={"quantity": "Сатылған саны"}), use_container_width=True)
    fig_top = px.bar(top_qty.head(5).reset_index(), x="quantity", y="product", orientation="h", color="product", title="Топ-5 тауар")
    fig_top.update_layout(font=dict(color="black", size=16), title_font=dict(color="black"))
    st.plotly_chart(fig_top, use_container_width=True)

    # ===== ТАПСЫРМА 19 =====
    st.header("Тапсырма 19. Дизайн")
    st.write("Дизайн: Ақ фон, қара әріп, қара жиекті KPI блоктары. Сандар анық көрінеді.")

    # ===== ТАПСЫРМА 20 =====
    st.header("Тапсырма 20. Нәтижені CSV ретінде жүктеу")
    st.write(f"Жүктелетін файлда {len(df_f)} жол бар.")
    st.download_button("CSV жүктеу", df_f.to_csv(index=False), "result.csv", mime="text/csv")

    # ===== БОНУС: Жаңа тауар =====
    st.header("БОНУС: Жаңа тауар қосу")
    with st.form("new_product"):
        p_name = st.text_input("Тауар аты")
        p_cat = st.selectbox("Санат", ["Электроника", "Киім", "Азық-түлік", "Косметика", "Спорт"])
        p_city = st.selectbox("Қала", ["Алматы", "Астана", "Шымкент", "Ақтөбе"])
        p_qty = st.number_input("Саны", min_value=1, value=1)
        p_price = st.number_input("Бағасы", min_value=0, value=1000)
        p_date = st.date_input("Күні")
        if st.form_submit_button("Қосу"):
            if p_name == "":
                st.warning("Тауар атын жаз!")
            else:
                st.success(f"{p_name} қосылды! Бағасы: {p_price} тг, Саны: {p_qty} дана, Табыс: {p_qty * p_price} тг")

else:
    st.info("CSV файлын жүктеңіз")
