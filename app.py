import streamlit as st
import pandas as pd
import plotly.express as px
import datetime

st.set_page_config(page_title="Sales Analytics", page_icon="📊", layout="wide")

# --- ДҰРЫС CSS: сан қара, кнопка күлгін, жазу көрінетін ---
st.markdown("""
<style>
.stApp { background: #FFFFFF !important; }
h1, h2, h3 { color: #000000 !important; text-align: center; }
[data-testid="stMetricValue"] { color: #000000 !important; font-size: 32px !important; font-weight: bold !important; }
[data-testid="stMetricLabel"] { color: #000000 !important; font-size: 18px !important; font-weight: bold !important; }
[data-testid="stMetric"] { background: #F2F2F2 !important; border: 2px solid #000000 !important; border-radius: 12px !important; padding: 15px !important; }
input, select, textarea { color: #000000 !important; background: #FFFFFF !important; border: 1px solid #000000 !important; }
button { background: #6a1b9a !important; color: #FFFFFF !important; font-size: 18px !important; font-weight: bold !important; border-radius: 10px !important; }
</style>
""", unsafe_allow_html=True)

st.title("SALES ANALYTICS DASHBOARD")
st.caption("Интернет-дүкеннің сатылымдарын талдау")

if "df" not in st.session_state:
    st.session_state.df = None

file = st.file_uploader("📂 CSV жүкте", type="csv")
if file is not None and st.session_state.df is None:
    st.session_state.df = pd.read_csv(file)

if st.session_state.df is not None:
    df_all = st.session_state.df.copy()
    df_all["revenue"] = df_all["quantity"] * df_all["price"]

    # ===== СОҢҒЫ ТАПСЫРМА: ЖАҢА ТАУАР ҚОСУ - НАҚТЫ ҚОСЫЛАДЫ =====
    st.sidebar.header("➕ Жаңа тауар қосу")
    with st.sidebar.form("add_form", clear_on_submit=True):
        p_name = st.text_input("Тауар аты *")
        p_cat = st.selectbox("Санат *", ["Электроника", "Киім", "Азық-түлік", "Косметика", "Спорт", "Үйге", "Ойыншық"])
        p_city = st.selectbox("Қала *", ["Алматы", "Астана", "Шымкент", "Ақтөбе", "Қарағанды", "Тараз"])
        p_qty = st.number_input("Саны", min_value=1, value=1)
        p_price = st.number_input("Бағасы тг", min_value=0, value=1000)
        p_date = st.date_input("Күні", value=datetime.date.today())
        add_btn = st.form_submit_button("✅ ҚОСУ")

    if add_btn:
        if p_name.strip() == "":
            st.sidebar.error("Тауар атын жаз!")
        else:
            new_row = pd.DataFrame([{"product": p_name.strip(), "category": p_cat, "city": p_city, "quantity": p_qty, "price": p_price, "date": str(p_date)}])
            st.session_state.df = pd.concat([st.session_state.df, new_row], ignore_index=True)
            st.sidebar.success(f"✅ {p_name} қосылды!")
            st.rerun()

    # Дайын мысалдар - 1 басумен
    st.sidebar.write("⚡ Дайын мысалдар:")
    if st.sidebar.button("🍎 Алма қосу - Азық-түлік"):
        st.session_state.df = pd.concat([st.session_state.df, pd.DataFrame([{"product": "Алма", "category": "Азық-түлік", "city": "Алматы", "quantity": 50, "price": 500, "date": "2026-12-23"}])], ignore_index=True)
        st.rerun()
    if st.sidebar.button("👕 Футболка қосу - Киім"):
        st.session_state.df = pd.concat([st.session_state.df, pd.DataFrame([{"product": "Футболка", "category": "Киім", "city": "Астана", "quantity": 20, "price": 8000, "date": "2026-12-23"}])], ignore_index=True)
        st.rerun()
    if st.sidebar.button("📱 Наушник қосу - Электроника"):
        st.session_state.df = pd.concat([st.session_state.df, pd.DataFrame([{"product": "Наушник", "category": "Электроника", "city": "Шымкент", "quantity": 10, "price": 15000, "date": "2026-12-23"}])], ignore_index=True)
        st.rerun()

    # Фильтр
    st.sidebar.header("🔎 Фильтр")
    cities = st.sidebar.multiselect("11. Қала", df_all["city"].unique(), default=df_all["city"].unique())
    cats = st.sidebar.multiselect("12. Санат", df_all["category"].unique(), default=df_all["category"].unique())
    df_f = df_all[df_all["city"].isin(cities)]
    df_f = df_f[df_f["category"].isin(cats)]

    # KPI - САНДАР ҚАРА, АНЫҚ
    st.header("Тапсырма 18. KPI")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("13. Жалпы табыс", f"{df_f['revenue'].sum():,.0f} тг")
    c2.metric("Сатылған тауар", f"{df_f['quantity'].sum():,.0f} дана")
    c3.metric("Тапсырыс саны", f"{len(df_f)}")
    c4.metric("Орташа чек", f"{df_f['revenue'].mean():,.0f} тг")
    st.divider()

    st.header("Тапсырма 1. Барлық ақпарат")
    st.write(f"Барлығы {len(df_f)} жол, {len(df_f.columns)} баған")
    st.dataframe(df_f, use_container_width=True)

    st.header("Тапсырма 2. Алғашқы 10 жол")
    st.dataframe(df_f.head(10), use_container_width=True)

    st.header("Тапсырма 3. Баған атаулары")
    for i, col in enumerate(list(df_f.columns), 1):
        st.write(f"{i}. {col}")
    st.success(f"Барлығы: {len(df_f.columns)} баған")

    # ===== 4-ТАПСЫРМА - ПУСТОЙ ЕМЕС, ТОЛТЫРЫЛДЫ =====
    st.header("Тапсырма 4. Деректердің жалпы саны")
    st.metric("Жалпы жол саны", f"{len(df_f)}")
    st.write(f"Түсініктеме: Кестеде **{len(df_f)}** тапсырыс бар. 1 жол = 1 тапсырыс.")
    st.dataframe(pd.DataFrame({"Көрсеткіш": ["Жалпы жол саны", "Баған саны"], "Мәні": [len(df_f), len(df_f.columns)]}), use_container_width=True)

    # ===== 5-ТАПСЫРМА - ПУСТОЙ ЕМЕС, ТОЛТЫРЫЛДЫ =====
    st.header("Тапсырма 5. Тауарлардың жалпы саны")
    total_qty = int(df_f['quantity'].sum())
    st.metric("Жалпы саны", f"{total_qty} дана")
    st.write(f"Түсініктеме: quantity бағанының қосындысы = **{total_qty} дана**")
    st.write("Әр тауар бойынша:")
    st.dataframe(df_f.groupby("product")["quantity"].sum().reset_index().rename(columns={"quantity": "Саны"}), use_container_width=True)

    st.header("Тапсырма 6. Ең қымбат тауар")
    max_row = df_f.loc[df_f["price"].idxmax()]
    st.metric("Ең қымбат баға", f"{max_row['price']:,.0f} тг")
    st.write(f"Тауар: **{max_row['product']}** | Қала: {max_row['city']} | Санат: {max_row['category']} | Саны: {max_row['quantity']}")

    st.header("Тапсырма 7. Ең арзан тауар")
    min_row = df_f.loc[df_f["price"].idxmin()]
    st.metric("Ең арзан баға", f"{min_row['price']:,.0f} тг")
    st.write(f"Тауар: **{min_row['product']}** | Қала: {min_row['city']} | Санат: {min_row['category']} | Саны: {min_row['quantity']}")

    st.header("Тапсырма 8. Орташа баға")
    st.metric("Орташа баға", f"{df_f['price'].mean():,.0f} тг")
    st.write(f"Формула: Барлық бағалар / тауар саны = {df_f['price'].mean():,.0f} тг")

    st.header("Тапсырма 9. Бағасы 50 000 тг-ден жоғары")
    expensive = df_f[df_f["price"] > 50000]
    st.metric("Табылды", f"{len(expensive)} тауар")
    st.dataframe(expensive, use_container_width=True)

    st.header("Тапсырма 10. Баға бойынша кему ретімен")
    st.dataframe(df_f.sort_values(by="price", ascending=False), use_container_width=True)

    st.header("Тапсырма 14. Қалалар бойынша диаграмма")
    city_data = df_f.groupby("city")["revenue"].sum().reset_index()
    st.plotly_chart(px.bar(city_data, x="city", y="revenue", color="city"), use_container_width=True)
    st.dataframe(city_data, use_container_width=True)

    st.header("Тапсырма 15. Санаттар бойынша дөңгелек диаграмма")
    cat_data = df_f.groupby("category")["revenue"].sum().reset_index()
    st.plotly_chart(px.pie(cat_data, names="category", values="revenue", hole=0.4), use_container_width=True)
    st.dataframe(cat_data, use_container_width=True)

    st.header("Тапсырма 16. Күндер бойынша динамика")
    day_data = df_f.groupby("date")["revenue"].sum().reset_index()
    st.plotly_chart(px.line(day_data, x="date", y="revenue", markers=True), use_container_width=True)

    st.header("Тапсырма 17. Ең көп сатылған тауар")
    top_qty = df_f.groupby("product")["quantity"].sum().sort_values(ascending=False)
    st.success(f"Ең көп сатылған: **{top_qty.index[0]}** — {top_qty.iloc[0]} дана")

    st.header("Тапсырма 19. Дизайн")
    st.write("Ақ фон, қара сандар, күлгін кнопка — бәрі анық көрінеді.")

    st.header("Тапсырма 20. CSV жүктеу")
    st.download_button("⬇️ CSV жүктеу", df_f.to_csv(index=False), "result.csv", mime="text/csv")

    # ===== СОҢҒЫ ТАПСЫРМАНЫҢ ДӘЛЕЛІ =====
    st.header("✅ СОҢҒЫ ТАПСЫРМА: Жаңа қосылған тауарлар")
    st.write(f"Қазір кестеде барлығы: **{len(df_all)} жол**. Жаңа тауар қоссаң, саны көбейеді!")
    st.dataframe(df_all.sort_values(by="product"), use_container_width=True)

else:
    st.info("CSV файлын жүктеңіз")
