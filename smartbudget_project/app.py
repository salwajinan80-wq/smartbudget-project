import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="SmartBudget AI", layout="wide")

# HEADER
st.title("💰 SmartBudget AI")
st.subheader("AI Personal Finance Assistant")

st.markdown("---")

# INPUT PENGHASILAN
penghasilan = st.number_input(
    "Masukkan Penghasilan Bulanan",
    min_value=0,
    step=100000
)

st.markdown("## 🛒 Input Pengeluaran")

# KATEGORI PENGELUARAN
kategori = [
    "Makanan",
    "Transportasi",
    "Belanja",
    "Hiburan",
    "Tagihan",
    "Kesehatan",
    "Pendidikan",
    "Lainnya"
]

data_pengeluaran = {}

col1, col2 = st.columns(2)

for i, item in enumerate(kategori):

    if i % 2 == 0:
        with col1:
            data_pengeluaran[item] = st.number_input(
                f"{item}",
                min_value=0,
                step=50000,
                key=item
            )
    else:
        with col2:
            data_pengeluaran[item] = st.number_input(
                f"{item}",
                min_value=0,
                step=50000,
                key=item
            )

# TOTAL
total_pengeluaran = sum(data_pengeluaran.values())
sisa_uang = penghasilan - total_pengeluaran

st.markdown("---")

# RINGKASAN
col1, col2, col3 = st.columns(3)

col1.metric(
    "💵 Penghasilan",
    f"Rp {penghasilan:,.0f}"
)

col2.metric(
    "💸 Pengeluaran",
    f"Rp {total_pengeluaran:,.0f}"
)

col3.metric(
    "💰 Sisa Uang",
    f"Rp {sisa_uang:,.0f}"
)

st.markdown("---")

# ANALISIS AI
st.subheader("🤖 Analisis AI")

if penghasilan > 0:

    persentase = (total_pengeluaran / penghasilan) * 100

    if persentase > 90:
        st.error("Pengeluaran terlalu besar! Kamu sangat boros bulan ini.")

    elif persentase > 70:
        st.warning("Pengeluaran cukup tinggi. Kurangi pengeluaran tidak penting.")

    else:
        st.success("Keuangan kamu masih aman dan terkendali.")

    terbesar = max(data_pengeluaran, key=data_pengeluaran.get)

    st.info(f"Pengeluaran terbesar ada pada kategori: {terbesar}")

st.markdown("---")

# DATAFRAME
df = pd.DataFrame({
    "Kategori": data_pengeluaran.keys(),
    "Jumlah": data_pengeluaran.values()
})

# PIE CHART
st.subheader("📊 Grafik Pengeluaran")

fig = px.pie(
    df,
    names="Kategori",
    values="Jumlah",
    title="Persentase Pengeluaran"
)

st.plotly_chart(fig, use_container_width=True)

# TABEL
st.subheader("📋 Tabel Pengeluaran")

st.dataframe(df)