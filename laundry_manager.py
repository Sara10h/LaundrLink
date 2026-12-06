
import streamlit as st
from supabase_client import buat_koneksi_supabase


AREAS = [
    "Jababeka",
    "Cikarang Baru",
    "Cikarang Selatan",
    "Cikarang Utara",
]


def daftar_laundry_pemilik(user_id):
    db = buat_koneksi_supabase()

    membership = (
        db.table("laundry_members")
        .select("laundry_id")
        .eq("user_id", user_id)
        .eq("member_role", "owner")
        .execute()
    )

    ids = [item["laundry_id"] for item in membership.data or []]

    if not ids:
        return []

    result = (
        db.table("laundries")
        .select("*")
        .in_("id", ids)
        .order("name")
        .execute()
    )

    return result.data or []


def simpan_laundry(data):
    db = buat_koneksi_supabase()

    return db.rpc(
        "create_owner_laundry",
        {
            "p_name": data["name"],
            "p_area": data["area"],
            "p_address": data["address"],
            "p_latitude": data["latitude"],
            "p_longitude": data["longitude"],
            "p_phone": data["phone"],
            "p_opening_hours": data["opening_hours"],
            "p_capacity_kg": data["capacity_kg"],
            "p_service_prices": data["service_prices"],
            "p_services": data["services"],
        },
    ).execute()


def edit_laundry(laundry_id, data):
    db = buat_koneksi_supabase()

    return db.rpc(
        "update_owner_laundry",
        {
            "p_laundry_id": laundry_id,
            "p_name": data["name"],
            "p_area": data["area"],
            "p_address": data["address"],
            "p_latitude": data["latitude"],
            "p_longitude": data["longitude"],
            "p_phone": data["phone"],
            "p_opening_hours": data["opening_hours"],
            "p_capacity_kg": data["capacity_kg"],
            "p_service_prices": data["service_prices"],
            "p_services": data["services"],
            "p_is_active": data["is_active"],
        },
    ).execute()


def hapus_laundry(laundry_id):
    db = buat_koneksi_supabase()

    return db.rpc(
        "delete_owner_laundry",
        {"p_laundry_id": laundry_id},
    ).execute()


def formulir_laundry(data_awal=None):
    data_awal = data_awal or {}

    with st.form("form_laundry", clear_on_submit=True):
        st.subheader(
            "Edit Laundry" if data_awal else "Tambah Laundry"
        )

        nama = st.text_input(
            "Nama Laundry",
            value=data_awal.get("name", "")
        )

        area = st.selectbox(
            "Area",
            AREAS,
            index=(
                AREAS.index(data_awal["area"])
                if data_awal.get("area") in AREAS else 0
            )
        )

        alamat = st.text_area(
            "Alamat Lengkap",
            value=data_awal.get("address", "")
        )

        col1, col2 = st.columns(2)

        with col1:
            latitude = st.number_input(
                "Latitude",
                value=float(data_awal.get("latitude") or -6.321),
                format="%.6f"
            )

        with col2:
            longitude = st.number_input(
                "Longitude",
                value=float(data_awal.get("longitude") or 107.145),
                format="%.6f"
            )

        telepon = st.text_input(
            "Nomor Telepon",
            value=data_awal.get("phone", "")
        )

        jam = st.text_input(
            "Jam Operasional",
            value=data_awal.get("opening_hours", "08:00-21:00"),
            help="Contoh: 08:00-21:00"
        )

        kapasitas = st.number_input(
            "Kapasitas Laundry (kg)",
            min_value=1.0,
            value=float(data_awal.get("capacity_kg") or 100),
            step=5.0
        )

        harga_layanan = data_awal.get("service_prices") or {}
        layanan_awal = data_awal.get("services") or ["regular", "express"]

        harga_reg = st.number_input(
            "Harga Regular per kg (Rp)",
            min_value=0,
            value=int(harga_layanan.get("reg", 7000)),
            step=500
        )

        harga_exp = st.number_input(
            "Harga Express per kg (Rp)",
            min_value=0,
            value=int(harga_layanan.get("exp", 12000)),
            step=500
        )

        services = st.multiselect(
            "Jenis Layanan",
            ["regular", "express"],
            default=[x for x in layanan_awal if x in ["regular", "express"]]
        )

        aktif = st.checkbox(
            "Laundry aktif",
            value=data_awal.get("is_active", True)
        )

        submitted = st.form_submit_button(
            "Simpan Laundry",
            type="primary",
            use_container_width=True
        )

    if not submitted:
        return None

    if not nama.strip() or not alamat.strip():
        st.error("Nama dan alamat laundry wajib diisi.")
        return None

    if not services:
        st.error("Pilih minimal satu jenis layanan.")
        return None

    return {
        "name": nama.strip(),
        "area": area,
        "address": alamat.strip(),
        "latitude": latitude,
        "longitude": longitude,
        "phone": telepon.strip(),
        "opening_hours": jam.strip(),
        "capacity_kg": kapasitas,
        "service_prices": {
            "reg": harga_reg,
            "exp": harga_exp,
        },
        "services": services,
        "is_active": aktif,
    }


def halaman_kelola_laundry(user_id):
    st.subheader("Kelola Laundry")
    st.caption("Kelola semua tempat laundry milikmu.")

    if "edit_laundry_id" not in st.session_state:
        st.session_state.edit_laundry_id = None

    if st.button("＋ Tambah Laundry", type="primary"):
        st.session_state.edit_laundry_id = "new"

    if st.session_state.edit_laundry_id == "new":
        data = formulir_laundry()

        if data:
            try:
                simpan_laundry(data)
                st.session_state.edit_laundry_id = None
                st.success("Laundry berhasil ditambahkan!")
                st.rerun()
            except Exception as e:
                st.error(f"Gagal menyimpan laundry: {e}")

    laundries = daftar_laundry_pemilik(user_id)

    if not laundries:
        st.info("Belum ada laundry. Tambahkan laundry pertamamu.")
        return

    for laundry in laundries:
        with st.container(border=True):
            st.markdown(f"**{laundry['name']}**")
            st.caption(
                f"{laundry['area']} · {laundry['address']}"
            )

            st.write(
                f"Kapasitas: {laundry['capacity_kg']} kg"
            )

            st.write(
                "Status: " + (
                    "Aktif" if laundry["is_active"] else "Nonaktif"
                )
            )

            col1, col2 = st.columns(2)

            with col1:
                if st.button(
                    "Edit",
                    key=f"edit_{laundry['id']}"
                ):
                    st.session_state.edit_laundry_id = laundry["id"]
                    st.rerun()

            with col2:
                if st.button(
                    "Hapus",
                    key=f"delete_{laundry['id']}"
                ):
                    st.session_state[
                        f"confirm_delete_{laundry['id']}"
                    ] = True

            if st.session_state.edit_laundry_id == laundry["id"]:
                data = formulir_laundry(laundry)

                if data:
                    try:
                        edit_laundry(laundry["id"], data)
                        st.session_state.edit_laundry_id = None
                        st.success("Laundry berhasil diperbarui!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Gagal memperbarui laundry: {e}")

            if st.session_state.get(
                f"confirm_delete_{laundry['id']}", False
            ):
                st.warning(
                    "Yakin ingin menghapus laundry ini? "
                    "Pastikan tidak ada pesanan yang perlu disimpan."
                )

                if st.button(
                    "Ya, hapus laundry",
                    key=f"confirm_yes_{laundry['id']}"
                ):
                    try:
                        hapus_laundry(laundry["id"])
                        st.session_state[
                            f"confirm_delete_{laundry['id']}"
                        ] = False
                        st.success("Laundry berhasil dihapus.")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Gagal menghapus laundry: {e}")
