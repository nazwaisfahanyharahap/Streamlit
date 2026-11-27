
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🏪 Kalkulator Pendapatan Warung")
st.write("Menghitung pendapatan dan keuntungan hasil penjualan warung.")

# Input data
st.subheader("Input Penjualan")

nama = st.text_input("Nama Barang")
modal = st.number_input("Harga Modal", min_value=0)
harga = st.number_input("Harga Jual", min_value=0)
jumlah = st.number_input("Jumlah Terjual", min_value=1, step=1)

# Menyimpan data
if "data" not in st.session_state:
    st.session_state.data = []

# Tombol hitung
if st.button("Hitung Pendapatan"):
    if nama == "" or harga == 0:
        st.warning("Lengkapi data terlebih dahulu!")
    else:
        pendapatan = harga * jumlah
        keuntungan = (harga - modal) * jumlah

        st.session_state.data.append({
            "Barang": nama,
            "Jumlah": jumlah,
            "Pendapatan": pendapatan,
            "Keuntungan": keuntungan
        })

        st.success("Data berhasil ditambahkan!")

# Menampilkan hasil
if st.session_state.data:

    df = pd.DataFrame(st.session_state.data)

    total_pendapatan = df["Pendapatan"].sum()
    total_keuntungan = df["Keuntungan"].sum()

    st.subheader("Hasil Perhitungan")

    col1, col2 = st.columns(2)

    col1.metric("Total Pendapatan", f"Rp {total_pendapatan:,.0f}")
    col2.metric("Total Keuntungan", f"Rp {total_keuntungan:,.0f}")

    # Tabel
    st.subheader("Riwayat Penjualan")
    st.dataframe(df, use_container_width=True)

    # Diagram batang
    st.subheader("Diagram Batang Pendapatan")

    grafik1 = px.bar(
        df,
        x="Barang",
        y="Pendapatan",
        title="Pendapatan Setiap Barang"
    )

    st.plotly_chart(grafik1, use_container_width=True)

    # Diagram garis
    st.subheader("Diagram Garis Keuntungan")

    grafik2 = px.line(
        df,
        x="Barang",
        y="Keuntungan",
        markers=True,
        title="Keuntungan Setiap Barang"
    )

    st.plotly_chart(grafik2, use_container_width=True)

    # Hapus data
    if st.button("Hapus Semua Data"):
        st.session_state.data = []
        st.rerun()
