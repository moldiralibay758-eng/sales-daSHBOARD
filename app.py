import streamlit as st
import pandas as pd
import plotly.express as px
import datetime

st.set_page_config(page_title="Sales Analytics", page_icon="📊", layout="wide")

# ===== ӘДЕМІ ҚАРА ДИЗАЙН, ЖАЗУ АНЫҚ КӨРІНЕТІН =====
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;800&family=Montserrat:wght@700&display=swap" rel="stylesheet">
<style>
.stApp { background: #111111 !important; font-family: 'Poppins', sans-serif !important; }
h1 { color: #FFD700 !important; font-family: 'Montserrat', sans-serif !important; text-align: center; font-size: 42px !important; text-shadow: 0 0 15px #FFD700; }
h2 { color: #FFFFFF !important; font-family: 'Montserrat', sans-serif !important; background: #222222; padding: 12px 18px; border-left: 6px solid #FFD700; border-radius: 10px; }
h3, p, div, span, label { color: #FFFFFF !important; font-family: 'Poppins', sans-serif !important; }
[data-testid="stMetricValue"] { color: #FFD700 !important; font-size: 34px !important; font-weight: 800 !important; }
[data-testid="stMetricLabel"] { color: #FFFFFF !important; font-size: 18px !important; font-weight: 600 !important; }
[data-testid="stMetric"] { background: #222222 !important; border: 2px solid #FFD700 !important; border-radius: 15px !important; padding: 18px !important; }
input, select, textarea { color: #000000 !important; background: #FFFFFF !important; border-radius: 8px !important; }
button { background: #FFD700 !important; color: #000000 !important; font-size: 18px !important; font-weight: 800 !important; border-radius: 12px !important; border: none !important; }
[data-testid="stSidebar"] { background: #1A1A1A !important; }
[data-testid="stSidebar"] p, [data-testid="stSidebar"] label, [data-testid="stSidebar"] span { color: #FFFFFF !important; }
</style>
""", unsafe_allow_html=True)

st.title("⭐ SALES ANALYTICS DASHBOARD ⭐")
st.markdown("<h3 style='text-align:center; color:#FFD700;'>Интернет-дүкеннің сатылымдарын талдау</h3>", unsafe_allow_html=True)

if "df" not in st.session_state:
    st.session_state.df = None

file = st.file_uploader("📂 CSV файлды жүкте", type="csv")
if file is not None and st.session_state.df is None:
    st.session_state.df = pd.read_csv(file)

if st.session_state.df is not None:
    df_all = st.session_state.df.copy()
    df_all["revenue"] = df_all["quantity"] * df_all["price"]

    # ===== ТАПСЫРМА 11-12: СҮЗГІЛЕР - СІЛТЕМЕ (SIDEBAR) =====
    st.sidebar.markdown("### 🔎 ТАПСЫРМА 11-12: СҮЗГІЛЕР")
    cities_sel = st.sidebar.multiselect("11. Қала бойынша сүзгі", df_all["city"].unique(), default=list(df_all["city"].unique()))
    cats_sel = st.sidebar.multiselect("12. Санат бойынша сүзгі", df_all["category"].unique(), default=list(df_all["category"].unique()))
    df_f = df_all[df_all["city"].isin(cities_sel)]
    df_f = df_f[df_f["category"].isin(cats_sel)]

    # ===== СОҢҒЫ ТАПСЫРМА: ЖАҢА ТАУАР ҚОСУ =====
    st.sidebar.markdown("### ➕ Жаңа тауар қосу")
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
    if st.sidebar.button("🍎 Алма қосу - Азық-түлік"):
        st.session_state.df = pd.concat([st.session_state.df, pd.DataFrame([{"product": "Алма", "category": "Азық-түлік", "city": "Алматы", "quantity": 50, "price": 500, "date": "2026-12-24"}])], ignore_index=True)
        st.rerun()
    if st.sidebar.button("👕 Футболка қосу - Киім"):
        st.session_state.df = pd.concat([st.session_state.df, pd.DataFrame([{"product": "Футболка", "category": "Киім", "city": "Астана", "quantity": 20, "price": 8000, "date": "2026-12-24"}])], ignore_index=True)
        st.rerun()

    # ===== ТАПСЫРМА 18: 4 KPI =====
    st.header("📊 Тапсырма 18. Dashboard-та 4 KPI")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("💰 Жалпы табыс", f"{df_f['revenue'].sum():,.0f} тг")
    c2.metric("📦 Сатылған тауар", f"{df_f['quantity'].sum():,.0f} дана")
    c3.metric("🧾 Тапсырыс саны", f"{len(df_f)}")
    c4.metric("🧮 Орташа чек", f"{df_f['revenue'].mean():,.0f} тг")

    st.divider()

    # ===== ТАПСЫРМА 1 =====
    st.header("📂 Тапсырма 1. CSV файлды жүктеу + Барлық ақпарат")
    st.write(f"Файлда барлығы **{len(df_f)} жол** және **{len(df_f.columns)} баған** бар.")
    st.dataframe(df_f, use_container_width=True)

    # ===== ТАПСЫРМА 2 =====
    st.header("📋 Тапсырма 2. Кестенің алғашқы 10 жолы")
    st.dataframe(df_f.head(10), use_container_width=True)

    # ===== ТАПСЫРМА 3 =====
    st.header("📋 Тапсырма 3. Барлық бағандардың атаулары")
    for i, col in enumerate(list(df_f.columns), 1):
        st.write(f"{i}. {col}")
    st.success(f"Барлығы: {len(df_f.columns)} баған")

    # ===== ТАПСЫРМА 4 =====
    st.header("📋 Тапсырма 4. Деректердің жалпы саны")
    st.metric("Жалпы жол саны", f"{len(df_f)}")
    st.write(f"Түсініктеме: Кестеде **{len(df_f)}** тапсырыс бар. 1 жол = 1 тапсырыс.")
    st.dataframe(pd.DataFrame({"Көрсеткіш": ["Жалпы жол саны", "Баған саны"], "Мәні": [len(df_f), len(df_f.columns)]}), use_container_width=True)

    # ===== ТАПСЫРМА 5 =====
    st.header("📋 Тапсырма 5. Тауарлардың жалпы саны")
    total_qty = int(df_f['quantity'].sum())
    st.metric("Жалпы саны", f"{total_qty} дана")
    st.write(f"Формула: quantity бағанының қосындысы = **{total_qty} дана**")
    st.dataframe(df_f.groupby("product")["quantity"].sum().reset_index().rename(columns={"quantity": "Саны"}), use_container_width=True)

    # ===== ТАПСЫРМА 6 =====
    st.header("💎 Тапсырма 6. Ең қымбат тауар")
    max_row = df_f.loc[df_f["price"].idxmax()]
    st.metric("Ең қымбат баға", f"{max_row['price']:,.0f} тг")
    st.write(f"Тауар: **{max_row['product']}** | Қала: {max_row['city']} | Санат: {max_row['category']} | Саны: {max_row['quantity']}")

    # ===== ТАПСЫРМА 7 =====
    st.header("💎 Тапсырма 7. Ең арзан тауар")
    min_row = df_f.loc[df_f["price"].idxmin()]
    st.metric("Ең арзан баға", f"{min_row['price']:,.0f} тг")
    st.write(f"Тауар: **{min_row['product']}** | Қала: {min_row['city']} | Санат: {min_row['category']} | Саны: {min_row['quantity']}")

    # ===== ТАПСЫРМА 8 =====
    st.header("💰 Тапсырма 8. Тауарлардың орташа бағасы")
    st.metric("Орташа баға", f"{df_f['price'].mean():,.0f} тг")
    st.write(f"Формула: Барлық бағалардың қосындысы / тауар саны = {df_f['price'].mean():,.0f} тг")

    # ===== ТАПСЫРМА 9 =====
    st.header("💰 Тапсырма 9. Бағасы 50 000 тг-ден жоғары тауарлар")
    expensive = df_f[df_f["price"] > 50000]
    st.metric("Табылды", f"{len(expensive)} тауар")
    st.dataframe(expensive, use_container_width=True)

    # ===== ТАПСЫРМА 10 =====
    st.header("🔽 Тапсырма 10. Баға бойынша кему ретімен сұрыптау")
    st.write("Ең қымбаттан ең арзанға қарай:")
    st.dataframe(df_f.sort_values(by="price", ascending=False), use_container_width=True)

    # ===== ТАПСЫРМА 11 - ЖЕКЕ БӨЛІММЕН ҚОСЫЛДЫ =====
    st.header("🏙️ Тапсырма 11. Қала бойынша сүзгі")
    st.write("Сол жақта (sidebar) қаланы таңда — кесте мен диаграмма бірден өзгереді!")
    st.write(f"✅ Қазір таңдалған қалалар: **{', '.join(cities_sel) if len(cities_sel)>0 else 'Ешқайсысы'}**")
    st.write(f"✅ Сүзгіден кейін қалған жол: **{len(df_f)}**")
    city_filter_data = df_f.groupby("city")["revenue"].sum().reset_index()
    st.dataframe(city_filter_data, use_container_width=True)
    st.write("Төменде сол жақтағы фильтр бойынша қалалар көрсетілген:")

    # ===== ТАПСЫРМА 12 - ЖЕКЕ БӨЛІММЕН ҚОСЫЛДЫ =====
    st.header("🎀 Тапсырма 12. Санат бойынша сүзгі")
    st.write("Сол жақта (sidebar) санатты таңда — кесте мен диаграмма бірден өзгереді!")
    st.write(f"✅ Қазір таңдалған санаттар: **{', '.join(cats_sel) if len(cats_sel)>0 else 'Ешқайсысы'}**")
    st.write(f"✅ Сүзгіден кейін қалған жол: **{len(df_f)}**")
    cat_filter_data = df_f.groupby("category")["revenue"].sum().reset_index()
    st.dataframe(cat_filter_data, use_container_width=True)

    # ===== ТАПСЫРМА 13 - ЖЕКЕ БӨЛІММЕН ҚОСЫЛДЫ =====
    st.header("💵 Тапсырма 13. Жалпы табыс - st.metric() арқылы")
    st.metric("Жалпы табыс", f"{df_f['revenue'].sum():,.0f} тг")
    st.write(f"Формула: **revenue = quantity × price**, барлығының қосындысы = **{df_f['revenue'].sum():,.0f} тг**")
    st.write(f"Тапсырыс саны: {len(df_f)}, Орташа чек: {df_f['revenue'].mean():,.0f} тг")
    st.dataframe(df_f[["product", "quantity", "price", "revenue"]], use_container_width=True)

    # ===== ТАПСЫРМА 14 - ЖЕКЕ БӨЛІММЕН ҚОСЫЛДЫ =====
    st.header("🏙️ Тапсырма 14. Қалалар бойынша сатылым диаграммасы")
    st.write("Қаланы сол жақтағы фильтрден өзгертсең — диаграмма да өзгереді!")
    city_data = df_f.groupby("city")["revenue"].sum().reset_index()
    fig_city = px.bar(city_data, x="city", y="revenue", color="city", title="Қалалар бойынша табыс", text="revenue", color_discrete_sequence=px.colors.qualitative.Bold)
    fig_city.update_layout(font=dict(color="white", size=16, family="Poppins"), title_font=dict(color="#FFD700", size=22), plot_bgcolor="#111111", paper_bgcolor="#111111", xaxis=dict(title_font=dict(color="white"), tickfont=dict(color="white")), yaxis=dict(title_font=dict(color="white"), tickfont=dict(color="white")))
    fig_city.update_traces(texttemplate="%{text:,.0f}", textposition="outside", textfont=dict(color="white", size=14))
    st.plotly_chart(fig_city, use_container_width=True)
    st.dataframe(city_data, use_container_width=True)

    # ===== ТАПСЫРМА 15 =====
    st.header("🎀 Тапсырма 15. Санаттар бойынша дөңгелек диаграмма")
    cat_data = df_f.groupby("category")["revenue"].sum().reset_index()
    fig_cat = px.pie(cat_data, names="category", values="revenue", hole=0.4, title="Санаттар бойынша үлес")
    fig_cat.update_layout(font=dict(color="white", size=16), title_font=dict(color="#FFD700", size=22), paper_bgcolor="#111111", legend=dict(font=dict(color="white")))
    fig_cat.update_traces(textfont=dict(color="white", size=14))
    st.plotly_chart(fig_cat, use_container_width=True)
    st.dataframe(cat_data, use_container_width=True)

    # ===== ТАПСЫРМА 16 =====
    st.header("📈 Тапсырма 16. Күндер бойынша сатылым динамикасы")
    day_data = df_f.groupby("date")["revenue"].sum().reset_index()
    fig_day = px.line(day_data, x="date", y="revenue", markers=True, title="Күндер бойынша динамика")
    fig_day.update_layout(font=dict(color="white", size=16), title_font=dict(color="#FFD700", size=22), plot_bgcolor="#111111", paper_bgcolor="#111111", xaxis=dict(tickfont=dict(color="white")), yaxis=dict(tickfont=dict(color="white")))
    st.plotly_chart(fig_day, use_container_width=True)
    st.dataframe(day_data, use_container_width=True)

    # ===== ТАПСЫРМА 17 =====
    st.header("🏆 Тапсырма 17. Ең көп сатылған тауар")
    top_qty = df_f.groupby("product")["quantity"].sum().sort_values(ascending=False)
    st.success(f"Ең көп сатылған: **{top_qty.index[0]}** — {top_qty.iloc[0]} дана")
    st.dataframe(top_qty.reset_index().rename(columns={"quantity": "Сатылған саны"}), use_container_width=True)

    # ===== ТАПСЫРМА 19 =====
    st.header("🎨 Тапсырма 19. Дизайн")
    st.write("✅ Фон: Қара (#111111)")
    st.write("✅ Тақырып: Сары, әдемі шрифт (Montserrat)")
    st.write("✅ Сандар: Сары, үлкен, қалың — қара фонда анық көрінеді")
    st.write("✅ KPI: 4 баған, сары жиекті қара блоктар")
    st.write("✅ Диаграммалар: Bar, Pie, Line — жазулары ақ")

    # ===== ТАПСЫРМА 20 =====
    st.header("⬇️ Тапсырма 20. Нәтижені CSV ретінде жүктеу")
    st.write(f"Жүктелетін файлда {len(df_f)} жол бар.")
    st.download_button("⬇️ CSV ЖҮКТЕУ", df_f.to_csv(index=False), "result.csv", mime="text/csv")

    st.header("✅ СОҢҒЫ: Жаңа қосылған тауарлар")
    st.write(f"Қазір кестеде барлығы: **{len(df_all)} жол**")
    st.dataframe(df_all.sort_values(by="product"), use_container_width=True)

else:
    st.info("CSV файлын жүктеңіз")
