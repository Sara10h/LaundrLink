
import streamlit as st
from supabase import create_client, Client


def buat_koneksi_supabase() -> Client:
    """
    Membuat satu Supabase client untuk setiap sesi pengguna Streamlit.
    Client tidak menggunakan cache global agar sesi login pengguna
    tidak tercampur dengan pengguna lain.
    """

    if "laundrlink_supabase" not in st.session_state:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]

        st.session_state["laundrlink_supabase"] = create_client(
            url,
            key
        )

    return st.session_state["laundrlink_supabase"]
