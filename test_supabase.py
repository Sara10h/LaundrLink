
import streamlit as st
from supabase_client import buat_koneksi_supabase

st.title("Tes Koneksi LaundrLink")

try:
    supabase = buat_koneksi_supabase()

    hasil = supabase.table("laundries").select("*").limit(5).execute()

    st.success("Berhasil terhubung ke Supabase!")
    st.write("Database LaundrLink aktif.")
    st.write("Data laundry:", hasil.data)

except Exception as e:
    st.error("Koneksi belum berhasil.")
    st.code(str(e))
