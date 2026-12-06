import json
import hashlib
import secrets
from pathlib import Path
from datetime import datetime

import streamlit as st

# =========================================================
# PENGATURAN APLIKASI
# =========================================================

st.set_page_config(
    page_title="LaundrLink",
    page_icon="🧺",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_DIR = Path(__file__).parent / "data"
USERS_FILE = DATA_DIR / "users.json"
LAUNDRIES_FILE = DATA_DIR / "laundries.json"
ORDERS_FILE = DATA_DIR / "orders.json"

DATA_DIR.mkdir(exist_ok=True)


def load_css():
    css_path = Path(__file__).parent / "style.css"
    if css_path.exists():
        st.markdown(
            f"<style>{css_path.read_text(encoding='utf-8')}</style>",
            unsafe_allow_html=True,
        )


load_css()

# =========================================================
# PENYIMPANAN DATA JSON
# =========================================================

def save_json(file_path, data):
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def load_json(file_path, default):
    if not file_path.exists():
        save_json(file_path, default)
        return default

    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return default


def get_users():
    return load_json(USERS_FILE, [])


def get_laundries():
    return load_json(LAUNDRIES_FILE, [])


def get_orders():
    return load_json(ORDERS_FILE, [])


def save_users(data):
    save_json(USERS_FILE, data)


def save_laundries(data):
    save_json(LAUNDRIES_FILE, data)


def save_orders(data):
    save_json(ORDERS_FILE, data)


get_users()
get_laundries()
get_orders()

# =========================================================
# BAHASA ID / EN
# =========================================================

TEXT = {
    "ID": {
        "app_tagline": "Temukan laundry dan kelola pesanan dalam satu tempat.",
        "login": "Masuk",
        "register": "Registrasi",
        "login_title": "Masuk ke akun",
        "register_title": "Buat akun baru",
        "name": "Nama lengkap",
        "email": "Email",
        "password": "Password",
        "confirm_password": "Ulangi password",
        "role": "Daftar sebagai",
        "customer": "Customer",
        "owner": "Pemilik",
        "create_account": "Buat akun",
        "logout": "Keluar",
        "welcome": "Selamat datang",
        "hello": "Halo",
        "menu": "Navigasi",
        "search_laundry": "Cari Laundry",
        "my_orders": "Pesanan Saya",
        "profile": "Profil",
        "orders": "Pesanan",
        "report": "Laporan",
        "manage_laundry": "Kelola Laundry",
        "language": "Bahasa",
        "search_placeholder": "Cari nama, area, atau alamat laundry",
        "no_laundry": "Laundry belum tersedia atau tidak ditemukan.",
        "area": "Area / kota",
        "address": "Alamat lengkap",
        "phone": "Nomor telepon / WhatsApp",
        "price": "Harga per kg (Rp)",
        "description": "Deskripsi layanan",
        "service": "Jenis layanan",
        "weight": "Berat cucian (kg)",
        "notes": "Catatan (opsional)",
        "make_order": "Buat pesanan",
        "dry_clean": "Cuci kering",
        "wash_iron": "Cuci dan setrika",
        "iron_only": "Setrika saja",
        "total": "Total",
        "status": "Status",
        "created": "Dibuat",
        "filter_status": "Filter berdasarkan status",
        "all": "Semua",
        "no_orders": "Belum ada pesanan.",
        "no_matching_orders": "Tidak ada pesanan untuk filter ini.",
        "cancel_order": "Batalkan pesanan",
        "order_success": "Pesanan berhasil dibuat.",
        "cancel_success": "Pesanan berhasil dibatalkan.",
        "payment_method": "Metode pembayaran",
        "bank_transfer": "Transfer bank",
        "ewallet": "E-wallet",
        "payment_details": "Detail pembayaran",
        "payment_status": "Status pembayaran",
        "payment_pending": "Menunggu pembayaran",
        "payment_review": "Menunggu konfirmasi pemilik",
        "paid": "Lunas",
        "payment_proof": "Bukti pembayaran",
        "payment_instructions": "Lakukan pembayaran ke detail milik pemilik laundry, lalu unggah bukti pembayaran.",
        "save": "Simpan",
        "save_changes": "Simpan perubahan",
        "add_laundry": "Tambah laundry",
        "save_laundry": "Simpan laundry",
        "laundry_added": "Laundry berhasil ditambahkan.",
        "laundry_updated": "Data laundry berhasil diperbarui.",
        "delete_laundry": "Hapus laundry",
        "confirm_delete": "Yakin ingin menghapus laundry ini?",
        "no_my_laundry": "Kamu belum memiliki laundry.",
        "owner_dashboard": "Dashboard Pemilik",
        "customer_dashboard": "Dashboard Customer",
        "summary": "Ringkasan",
        "laundry_count": "Jumlah Laundry",
        "incoming_orders": "Pesanan Masuk",
        "processing_orders": "Pesanan Berjalan",
        "completed_orders": "Pesanan Selesai",
        "revenue": "Pendapatan",
        "payment_settings": "Pengaturan penerimaan pembayaran",
        "bank_name": "Nama bank",
        "account_name": "Nama pemilik rekening",
        "account_number": "Nomor rekening",
        "wallet_name": "Nama e-wallet",
        "wallet_number": "Nomor akun e-wallet",
        "save_payment": "Simpan detail pembayaran",
        "payment_saved": "Detail pembayaran berhasil disimpan.",
        "update_status": "Ubah status pesanan",
        "save_status": "Simpan status",
        "status_saved": "Status pesanan diperbarui.",
        "confirm_payment": "Konfirmasi pembayaran lunas",
        "payment_confirmed": "Pembayaran dikonfirmasi lunas.",
        "customer_name": "Nama customer",
        "no_assigned_orders": "Belum ada pesanan untuk laundry ini.",
        "profile_title": "Profil akun",
        "role_label": "Jenis akun",
        "email_label": "Email",
        "profile_saved": "Profil berhasil diperbarui.",
        "edit_profile": "Edit profil",
        "report_title": "Laporan",
        "total_orders": "Total pesanan",
        "paid_orders": "Pesanan lunas",
        "unpaid_orders": "Belum lunas",
        "revenue_completed": "Pendapatan dari pesanan selesai",
        "required_fields": "Mohon lengkapi semua kolom wajib.",
        "email_exists": "Email tersebut sudah terdaftar.",
        "password_mismatch": "Password dan konfirmasi password tidak sama.",
        "password_short": "Password harus minimal 6 karakter.",
        "login_failed": "Email atau password salah.",
        "registration_success": "Registrasi berhasil. Silakan login.",
        "select_laundry": "Pilih laundry",
        "no_owner_laundry": "Kamu belum menambahkan laundry.",
        "payment_not_set": "Pemilik belum mengatur detail pembayaran untuk metode ini.",
        "upload_proof": "Unggah bukti pembayaran",
        "submit_proof": "Kirim bukti pembayaran",
        "proof_sent": "Bukti pembayaran dikirim. Menunggu konfirmasi pemilik.",
        "proof_missing": "Unggah bukti pembayaran terlebih dahulu.",
        "proof_filename": "Nama file bukti",
        "processing": "Diproses",
        "ready": "Siap diambil",
        "finished": "Selesai",
        "waiting": "Menunggu",
        "cancelled": "Dibatalkan",
        "owner_orders": "Pesanan",
        "edit_laundry": "Edit laundry",
        "laundry_name": "Nama laundry",
        "price_per_kg": "Harga per kg (Rp)",
        "cancel": "Batal",
        "choose_laundry": "Pilih laundry",
        "delete": "Hapus",
        "edit": "Edit",
        "saved": "Perubahan berhasil disimpan.",
        "profile_name": "Nama",
        "save_profile": "Simpan profil",
        "payment_instructions_owner": "Isi informasi rekening atau e-wallet yang akan ditampilkan kepada pelanggan.",
        "wallet_account_name": "Nama pemilik e-wallet",
        "bank_account": "Nomor rekening",
        "confirm_delete_message": "Yakin ingin menghapus laundry ini?",
        "laundry_deleted": "Laundry berhasil dihapus.",
        "add_new_laundry": "Tambah laundry baru",
        "owner_no_laundry": "Kamu belum memiliki laundry. Tambahkan laundry terlebih dahulu.",
        "select_action": "Pilih menu di sidebar.",
    },
    "EN": {
        "app_tagline": "Find laundry services and manage orders in one place.",
        "login": "Login",
        "register": "Sign up",
        "login_title": "Log in to your account",
        "register_title": "Create a new account",
        "name": "Full name",
        "email": "Email",
        "password": "Password",
        "confirm_password": "Confirm password",
        "role": "Register as",
        "customer": "Customer",
        "owner": "Owner",
        "create_account": "Create account",
        "logout": "Log out",
        "welcome": "Welcome",
        "hello": "Hello",
        "menu": "Navigation",
        "search_laundry": "Find Laundry",
        "my_orders": "My Orders",
        "profile": "Profile",
        "orders": "Orders",
        "report": "Reports",
        "manage_laundry": "Manage Laundry",
        "language": "Language",
        "search_placeholder": "Search laundry name, area, or address",
        "no_laundry": "No laundry found or available yet.",
        "area": "Area / city",
        "address": "Full address",
        "phone": "Phone / WhatsApp",
        "price": "Price per kg (IDR)",
        "description": "Service description",
        "service": "Service type",
        "weight": "Laundry weight (kg)",
        "notes": "Notes (optional)",
        "make_order": "Place order",
        "dry_clean": "Dry cleaning",
        "wash_iron": "Wash and iron",
        "iron_only": "Iron only",
        "total": "Total",
        "status": "Status",
        "created": "Created",
        "filter_status": "Filter by status",
        "all": "All",
        "no_orders": "No orders yet.",
        "no_matching_orders": "No orders match this filter.",
        "cancel_order": "Cancel order",
        "order_success": "Order placed successfully.",
        "cancel_success": "Order cancelled.",
        "payment_method": "Payment method",
        "bank_transfer": "Bank transfer",
        "ewallet": "E-wallet",
        "payment_details": "Payment details",
        "payment_status": "Payment status",
        "payment_pending": "Awaiting payment",
        "payment_review": "Awaiting owner confirmation",
        "paid": "Paid",
        "payment_proof": "Payment proof",
        "payment_instructions": "Pay using the laundry owner's details, then upload your payment proof.",
        "save": "Save",
        "save_changes": "Save changes",
        "add_laundry": "Add laundry",
        "save_laundry": "Save laundry",
        "laundry_added": "Laundry added successfully.",
        "laundry_updated": "Laundry updated successfully.",
        "delete_laundry": "Delete laundry",
        "confirm_delete": "Are you sure you want to delete this laundry?",
        "no_my_laundry": "You have not added any laundry.",
        "owner_dashboard": "Owner Dashboard",
        "customer_dashboard": "Customer Dashboard",
        "summary": "Summary",
        "laundry_count": "Laundry count",
        "incoming_orders": "Incoming orders",
        "processing_orders": "Active orders",
        "completed_orders": "Completed orders",
        "revenue": "Revenue",
        "payment_settings": "Payment receiving settings",
        "bank_name": "Bank name",
        "account_name": "Account holder name",
        "account_number": "Account number",
        "wallet_name": "E-wallet name",
        "wallet_number": "E-wallet account number",
        "save_payment": "Save payment details",
        "payment_saved": "Payment details saved.",
        "update_status": "Update order status",
        "save_status": "Save status",
        "status_saved": "Order status updated.",
        "confirm_payment": "Confirm payment as paid",
        "payment_confirmed": "Payment confirmed as paid.",
        "customer_name": "Customer name",
        "no_assigned_orders": "No orders for this laundry yet.",
        "profile_title": "Account profile",
        "role_label": "Account type",
        "email_label": "Email",
        "profile_saved": "Profile updated.",
        "edit_profile": "Edit profile",
        "report_title": "Reports",
        "total_orders": "Total orders",
        "paid_orders": "Paid orders",
        "unpaid_orders": "Unpaid orders",
        "revenue_completed": "Revenue from completed orders",
        "required_fields": "Please complete all required fields.",
        "email_exists": "This email is already registered.",
        "password_mismatch": "Passwords do not match.",
        "password_short": "Password must be at least 6 characters.",
        "login_failed": "Incorrect email or password.",
        "registration_success": "Registration successful. Please log in.",
        "select_laundry": "Select laundry",
        "no_owner_laundry": "You have not added any laundry.",
        "payment_not_set": "The owner has not configured this payment method.",
        "upload_proof": "Upload payment proof",
        "submit_proof": "Submit payment proof",
        "proof_sent": "Payment proof submitted. Awaiting owner confirmation.",
        "proof_missing": "Please upload payment proof first.",
        "proof_filename": "Payment proof filename",
        "processing": "Processing",
        "ready": "Ready for pickup",
        "finished": "Completed",
        "waiting": "Pending",
        "cancelled": "Cancelled",
        "owner_orders": "Orders",
        "edit_laundry": "Edit laundry",
        "laundry_name": "Laundry name",
        "price_per_kg": "Price per kg (IDR)",
        "cancel": "Cancel",
        "choose_laundry": "Select laundry",
        "delete": "Delete",
        "edit": "Edit",
        "saved": "Changes saved successfully.",
        "profile_name": "Name",
        "save_profile": "Save profile",
        "payment_instructions_owner": "Enter the bank or e-wallet details that customers will see.",
        "wallet_account_name": "E-wallet account holder",
        "bank_account": "Bank account number",
        "confirm_delete_message": "Are you sure you want to delete this laundry?",
        "laundry_deleted": "Laundry deleted.",
        "add_new_laundry": "Add new laundry",
        "owner_no_laundry": "You do not have a laundry yet. Add one first.",
        "select_action": "Choose a menu from the sidebar.",
    },
}


# Kapitalisasi huruf pertama setiap teks terjemahan
for language in TEXT:
    for key, value in TEXT[language].items():
        if isinstance(value, str) and value:
            TEXT[language][key] = value[0].upper() + value[1:]


def t(key):
    language = st.session_state.get("language", "ID")
    return TEXT.get(language, TEXT["ID"]).get(key, key)


def language_selector(key="language_selector"):
    current = st.session_state.get("language", "ID")
    selected = st.radio(
        t("language"),
        ["ID", "EN"],
        horizontal=True,
        index=0 if current == "ID" else 1,
        key=key,
    )
    if selected != current:
        st.session_state["language"] = selected
        st.rerun()


# =========================================================
# FUNGSI BANTUAN
# =========================================================

def make_id():
    return secrets.token_hex(8)


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def format_rupiah(value):
    try:
        return f"Rp{int(value):,}".replace(",", ".")
    except (TypeError, ValueError):
        return "Rp0"


def current_user():
    user_id = st.session_state.get("user_id")
    if not user_id:
        return None
    return next(
        (user for user in get_users() if user.get("id") == user_id),
        None,
    )


def logout():
    st.session_state.pop("user_id", None)
    st.rerun()


def get_laundry_by_id(laundry_id):
    return next(
        (laundry for laundry in get_laundries()
         if laundry.get("id") == laundry_id),
        None,
    )


def status_label(status):
    labels = {
        "Menunggu": "Menunggu" if st.session_state.get("language", "ID") == "ID" else "Pending",
        "Diproses": t("processing"),
        "Siap diambil": t("ready"),
        "Selesai": t("finished"),
        "Dibatalkan": t("cancelled"),
    }
    return labels.get(status, status)


def payment_status_label(status):
    labels = {
        "Menunggu pembayaran": t("payment_pending"),
        "Menunggu konfirmasi": t("payment_review"),
        "Lunas": t("paid"),
    }
    return labels.get(status, status)


# =========================================================
# LOGIN DAN REGISTRASI
# =========================================================

def page_auth():
    language_selector("auth_language")
    st.title("🧺 LaundrLink")
    st.write(t("app_tagline"))

    login_tab, register_tab = st.tabs([t("login"), t("register")])

    with login_tab:
        st.subheader(t("login_title"))

        with st.form("login_form"):
            email = st.text_input(t("email"), key="login_email").strip().lower()
            password = st.text_input(
                t("password"),
                type="password",
                key="login_password",
            )
            submitted = st.form_submit_button(
                t("login"),
                use_container_width=True,
            )

        if submitted:
            found_user = next(
                (
                    user for user in get_users()
                    if user.get("email") == email
                    and user.get("password") == hash_password(password)
                ),
                None,
            )
            if found_user:
                st.session_state["user_id"] = found_user["id"]
                st.rerun()
            else:
                st.error(t("login_failed"))

    with register_tab:
        st.subheader(t("register_title"))

        with st.form("register_form"):
            name = st.text_input(t("name"), key="register_name")
            email = st.text_input(t("email"), key="register_email").strip().lower()
            password = st.text_input(
                t("password"),
                type="password",
                key="register_password",
            )
            confirm_password = st.text_input(
                t("confirm_password"),
                type="password",
                key="register_confirm_password",
            )
            role_label = st.selectbox(
                t("role"),
                [t("customer"), t("owner")],
            )
            submitted = st.form_submit_button(
                t("create_account"),
                use_container_width=True,
            )

        if submitted:
            if not name.strip() or not email or not password:
                st.error(t("required_fields"))
            elif password != confirm_password:
                st.error(t("password_mismatch"))
            elif len(password) < 6:
                st.error(t("password_short"))
            elif any(user.get("email") == email for user in get_users()):
                st.error(t("email_exists"))
            else:
                role = "Customer" if role_label == t("customer") else "Pemilik"
                users = get_users()
                users.append({
                    "id": make_id(),
                    "name": name.strip(),
                    "email": email,
                    "password": hash_password(password),
                    "role": role,
                    "created_at": datetime.now().isoformat(timespec="seconds"),
                    "payment_settings": {},
                })
                save_users(users)
                st.success(t("registration_success"))


# =========================================================
# KOMPONEN PESANAN
# =========================================================

ORDER_STATUSES = [
    "Menunggu",
    "Diproses",
    "Siap diambil",
    "Selesai",
    "Dibatalkan",
]

PAYMENT_STATUSES = [
    "Menunggu pembayaran",
    "Menunggu konfirmasi",
    "Lunas",
]


def get_payment_details(laundry, method):
    owner = next(
        (
            user for user in get_users()
            if user.get("id") == laundry.get("owner_id")
        ),
        {},
    )
    settings = owner.get("payment_settings", {})

    if method == "Transfer bank":
        return {
            "name": settings.get("bank_name", ""),
            "account_name": settings.get("account_name", ""),
            "account_number": settings.get("account_number", ""),
        }

    return {
        "name": settings.get("wallet_name", ""),
        "account_name": settings.get("wallet_account_name", ""),
        "account_number": settings.get("wallet_number", ""),
    }


def show_order_card(order, show_customer=False, owner_view=False):
    with st.container(border=True):
        st.markdown(f"### {order.get('laundry_name', '-')}")
        if show_customer:
            st.write(
                f"**{t('customer_name')}:** "
                f"{order.get('customer_name', '-')}"
            )

        st.write(
            f"**{t('service')}:** {order.get('service', '-')} — "
            f"{order.get('weight', 0)} kg"
        )
        st.write(f"**{t('total')}:** {format_rupiah(order.get('total', 0))}")
        st.write(
            f"**{t('status')}:** "
            f"{status_label(order.get('status', 'Menunggu'))}"
        )
        st.write(
            f"**{t('payment_method')}:** "
            f"{order.get('payment_method', '-')}"
        )
        st.write(
            f"**{t('payment_status')}:** "
            f"{payment_status_label(order.get('payment_status', 'Menunggu pembayaran'))}"
        )
        st.caption(f"{t('created')}: {order.get('created_at', '-')}")

        if order.get("notes"):
            st.write(f"**{t('notes')}:** {order['notes']}")

        if order.get("payment_proof"):
            st.write(f"**{t('proof_filename')}:** {order['payment_proof']}")

        if owner_view and order.get("payment_status") == "Menunggu konfirmasi":
            if st.button(
                t("confirm_payment"),
                key=f"confirm_payment_{order['id']}",
            ):
                orders = get_orders()
                for item in orders:
                    if item.get("id") == order["id"]:
                        item["payment_status"] = "Lunas"
                        break
                save_orders(orders)
                st.success(t("payment_confirmed"))
                st.rerun()


def show_manage_orders(orders):
    if not orders:
        st.info(t("no_orders"))
        return

    for order in reversed(orders):
        show_order_card(order, show_customer=True, owner_view=True)

        current_status = order.get("status", "Menunggu")
        current_index = (
            ORDER_STATUSES.index(current_status)
            if current_status in ORDER_STATUSES
            else 0
        )

        new_status = st.selectbox(
            t("update_status"),
            ORDER_STATUSES,
            index=current_index,
            format_func=status_label,
            key=f"status_{order['id']}",
        )

        if st.button(t("save_status"), key=f"save_status_{order['id']}"):
            all_orders = get_orders()
            for item in all_orders:
                if item.get("id") == order["id"]:
                    item["status"] = new_status
                    break
            save_orders(all_orders)
            st.success(t("status_saved"))
            st.rerun()


# =========================================================
# CUSTOMER: CARI LAUNDRY
# =========================================================

def page_customer_search(user):
    st.title(t("search_laundry"))

    laundries = get_laundries()
    search = st.text_input(t("search_placeholder"))

    filtered_laundries = [
        laundry for laundry in laundries
        if search.lower() in (
            laundry.get("name", "")
            + " "
            + laundry.get("area", "")
            + " "
            + laundry.get("address", "")
        ).lower()
    ]

    if not filtered_laundries:
        st.info(t("no_laundry"))
        return

    for laundry in filtered_laundries:
        with st.container(border=True):
            st.markdown(f"### {laundry.get('name', '-')}")
            st.write(
                f"📍 {laundry.get('area', '-')} — "
                f"{laundry.get('address', '-')}"
            )
            st.write(
                f"**{t('price')}:** "
                f"{format_rupiah(laundry.get('price_per_kg', 0))}"
            )
            st.write(f"**{t('phone')}:** {laundry.get('phone', '-')}")
            if laundry.get("description"):
                st.write(laundry["description"])

            with st.form(f"order_form_{laundry['id']}"):
                weight = st.number_input(
                    t("weight"),
                    min_value=0.5,
                    max_value=1000.0,
                    value=1.0,
                    step=0.5,
                    key=f"weight_{laundry['id']}",
                )
                service = st.selectbox(
                    t("service"),
                    [t("dry_clean"), t("wash_iron"), t("iron_only")],
                    key=f"service_{laundry['id']}",
                )
                payment_method_label = st.selectbox(
                    t("payment_method"),
                    [t("bank_transfer"), t("ewallet")],
                    key=f"payment_method_{laundry['id']}",
                )
                notes = st.text_area(
                    t("notes"),
                    key=f"notes_{laundry['id']}",
                )
                submitted = st.form_submit_button(t("make_order"))

            if submitted:
                method = (
                    "Transfer bank"
                    if payment_method_label == t("bank_transfer")
                    else "E-wallet"
                )
                payment_details = get_payment_details(laundry, method)

                new_order = {
                    "id": make_id(),
                    "customer_id": user["id"],
                    "customer_name": user["name"],
                    "laundry_id": laundry["id"],
                    "laundry_name": laundry["name"],
                    "weight": weight,
                    "service": service,
                    "notes": notes.strip(),
                    "total": round(
                        weight * float(laundry.get("price_per_kg", 0))
                    ),
                    "status": "Menunggu",
                    "payment_method": method,
                    "payment_status": "Menunggu pembayaran",
                    "payment_details": payment_details,
                    "payment_proof": "",
                    "created_at": datetime.now().isoformat(timespec="seconds"),
                }

                orders = get_orders()
                orders.append(new_order)
                save_orders(orders)
                st.success(t("order_success"))
                st.rerun()

# =========================================================
# CUSTOMER: PESANAN SAYA
# =========================================================

def page_customer_orders(user):
    st.title(t("my_orders"))

    my_orders = [
        order for order in get_orders()
        if order.get("customer_id") == user["id"]
    ]

    status_filter_labels = [
        t("all"),
        status_label("Menunggu"),
        status_label("Diproses"),
        status_label("Siap diambil"),
        status_label("Selesai"),
        status_label("Dibatalkan"),
    ]
    selected_filter = st.selectbox(
        t("filter_status"),
        status_filter_labels,
        key="customer_status_filter",
    )

    if selected_filter != t("all"):
        status_by_label = {
            status_label(status): status for status in ORDER_STATUSES
        }
        selected_status = status_by_label.get(selected_filter)
        my_orders = [
            order for order in my_orders
            if order.get("status") == selected_status
        ]

    if not my_orders:
        st.info(t("no_matching_orders"))
        return

    for order in reversed(my_orders):
        with st.container(border=True):
            show_order_card(order)

            details = order.get("payment_details", {})
            if details:
                st.subheader(t("payment_details"))
                if order.get("payment_method") == "Transfer bank":
                    st.write(f"{t('bank_name')}: {details.get('name', '-')}")
                else:
                    st.write(f"{t('wallet_name')}: {details.get('name', '-')}")
                st.write(
                    f"{t('account_name')}: "
                    f"{details.get('account_name', '-')}"
                )
                st.write(
                    f"{t('account_number')}: "
                    f"{details.get('account_number', '-')}"
                )

            if order.get("payment_status") == "Menunggu pembayaran":
                st.info(t("payment_instructions"))
                proof = st.file_uploader(
                    t("upload_proof"),
                    type=["png", "jpg", "jpeg", "pdf"],
                    key=f"proof_{order['id']}",
                )
                if st.button(
                    t("submit_proof"),
                    key=f"submit_proof_{order['id']}",
                ):
                    if proof is None:
                        st.error(t("proof_missing"))
                    else:
                        orders = get_orders()
                        for item in orders:
                            if item.get("id") == order["id"]:
                                item["payment_proof"] = proof.name
                                item["payment_status"] = "Menunggu konfirmasi"
                                break
                        save_orders(orders)
                        st.success(t("proof_sent"))
                        st.rerun()

            if order.get("status") == "Menunggu":
                if st.button(
                    t("cancel_order"),
                    key=f"cancel_{order['id']}",
                ):
                    orders = get_orders()
                    for item in orders:
                        if item.get("id") == order["id"]:
                            item["status"] = "Dibatalkan"
                            break
                    save_orders(orders)
                    st.success(t("cancel_success"))
                    st.rerun()


# =========================================================
# CUSTOMER: PROFIL
# =========================================================

def page_customer_profile(user):
    st.title(t("profile_title"))
    st.write(f"**{t('name')}:** {user.get('name', '-')}")
    st.write(f"**{t('email_label')}:** {user.get('email', '-')}")
    st.write(f"**{t('role_label')}:** {t('customer')}")


# =========================================================
# TEKS TAMBAHAN PEMILIK
# =========================================================

def get_owner_laundries(user):
    return [
        laundry for laundry in get_laundries()
        if str(laundry.get("owner_id", "")) == str(user.get("id", ""))
    ]


def get_owner_orders(user):
    owner_laundry_ids = {
        str(laundry.get("id", ""))
        for laundry in get_owner_laundries(user)
    }

    return [
        order for order in get_orders()
        if str(order.get("laundry_id", "")) in owner_laundry_ids
    ]


def page_owner_dashboard(user):
    st.title(t("owner_dashboard"))
    laundries = get_owner_laundries(user)
    orders = get_owner_orders(user)

    incoming = [
        order for order in orders
        if order.get("status", "Menunggu") == "Menunggu"
    ]
    processing = [
        order for order in orders
        if order.get("status") in ["Diproses", "Siap diambil"]
    ]

    revenue = sum(
        float(order.get("total", 0) or 0)
        for order in orders
        if order.get("payment_status") == "Lunas"
    )

    col1, col2 = st.columns(2)
    col1.metric(t("laundry_count"), len(laundries))
    col2.metric(t("incoming_orders"), len(incoming))

    col3, col4 = st.columns(2)
    col3.metric(t("processing_orders"), len(processing))
    col4.metric(t("revenue"), format_rupiah(revenue))

    st.subheader(t("owner_orders"))
    if not orders:
        st.info(t("no_orders"))
    else:
        show_manage_orders(orders)


def page_owner_manage_laundry(user):
    st.title(t("manage_laundry"))

    laundries = get_owner_laundries(user)

    if laundries:
        st.subheader(t("edit_laundry"))
        laundry_options = {
            f"{item.get('name', 'Laundry')} — {item.get('area', '')}": item
            for item in laundries
        }
        selected_label = st.selectbox(
            t("choose_laundry"),
            list(laundry_options.keys()),
            key="owner_edit_laundry_select",
        )
        selected_laundry = laundry_options[selected_label]

        with st.form("edit_laundry_form"):
            edit_name = st.text_input(
                t("laundry_name"),
                value=selected_laundry.get("name", ""),
            )
            edit_area = st.text_input(
                t("area"),
                value=selected_laundry.get("area", ""),
            )
            edit_address = st.text_input(
                t("address"),
                value=selected_laundry.get("address", ""),
            )
            edit_phone = st.text_input(
                t("phone"),
                value=selected_laundry.get("phone", ""),
            )
            edit_price = st.number_input(
                t("price_per_kg"),
                min_value=0,
                value=int(selected_laundry.get("price_per_kg", 0) or 0),
                step=1000,
            )
            edit_description = st.text_area(
                t("description"),
                value=selected_laundry.get("description", ""),
            )

            update_clicked = st.form_submit_button(t("save_changes"))

        if update_clicked:
            if not edit_name.strip() or not edit_area.strip():
                st.error(t("required_fields"))
            else:
                all_laundries = get_laundries()
                for item in all_laundries:
                    if str(item.get("id")) == str(selected_laundry.get("id")):
                        item["name"] = edit_name.strip()
                        item["area"] = edit_area.strip()
                        item["address"] = edit_address.strip()
                        item["phone"] = edit_phone.strip()
                        item["price_per_kg"] = int(edit_price)
                        item["description"] = edit_description.strip()
                        break

                save_laundries(all_laundries)
                st.success(t("laundry_updated"))
                st.rerun()

        with st.expander(t("delete_laundry")):
            st.warning(t("confirm_delete_message"))
            if st.button(
                t("delete_laundry"),
                key=f"delete_laundry_{selected_laundry.get('id')}",
            ):
                all_laundries = get_laundries()
                all_laundries = [
                    item for item in all_laundries
                    if str(item.get("id")) != str(selected_laundry.get("id"))
                ]
                save_laundries(all_laundries)
                st.success(t("laundry_deleted"))
                st.rerun()

    st.divider()
    st.subheader(t("add_new_laundry"))

    with st.form("add_laundry_form", clear_on_submit=True):
        new_name = st.text_input(t("laundry_name"))
        new_area = st.text_input(t("area"))
        new_address = st.text_input(t("address"))
        new_phone = st.text_input(t("phone"))
        new_price = st.number_input(
            t("price_per_kg"),
            min_value=0,
            value=0,
            step=1000,
        )
        new_description = st.text_area(t("description"))

        add_clicked = st.form_submit_button(t("add_laundry"))

    if add_clicked:
        if not new_name.strip() or not new_area.strip():
            st.error(t("required_fields"))
        else:
            all_laundries = get_laundries()
            all_laundries.append({
                "id": make_id(),
                "owner_id": user.get("id"),
                "name": new_name.strip(),
                "area": new_area.strip(),
                "address": new_address.strip(),
                "phone": new_phone.strip(),
                "price_per_kg": int(new_price),
                "description": new_description.strip(),
                "created_at": datetime.now().isoformat(),
            })
            save_laundries(all_laundries)
            st.success(t("laundry_added"))
            st.rerun()

    if not laundries:
        st.info(t("owner_no_laundry"))


def page_owner_payment_settings(user):
    st.title(t("payment_settings"))
    st.info(t("payment_instructions_owner"))

    settings = user.get("payment_settings", {}) or {}

    with st.form("owner_payment_settings_form"):
        st.subheader(t("bank_transfer"))
        bank_name = st.text_input(
            t("bank_name"),
            value=settings.get("bank_name", ""),
        )
        account_name = st.text_input(
            t("account_name"),
            value=settings.get("account_name", ""),
        )
        account_number = st.text_input(
            t("bank_account"),
            value=settings.get("account_number", ""),
        )

        st.subheader(t("ewallet"))
        wallet_name = st.text_input(
            t("wallet_name"),
            value=settings.get("wallet_name", ""),
        )
        wallet_account_name = st.text_input(
            t("wallet_account_name"),
            value=settings.get("wallet_account_name", ""),
        )
        wallet_number = st.text_input(
            t("wallet_number"),
            value=settings.get("wallet_number", ""),
        )

        save_clicked = st.form_submit_button(t("save_payment"))

    if save_clicked:
        all_users = get_users()
        for stored_user in all_users:
            if str(stored_user.get("id")) == str(user.get("id")):
                stored_user["payment_settings"] = {
                    "bank_name": bank_name.strip(),
                    "account_name": account_name.strip(),
                    "account_number": account_number.strip(),
                    "wallet_name": wallet_name.strip(),
                    "wallet_account_name": wallet_account_name.strip(),
                    "wallet_number": wallet_number.strip(),
                }
                user["payment_settings"] = stored_user["payment_settings"]
                break

        save_users(all_users)
        st.success(t("payment_saved"))
        st.rerun()


def page_owner_report(user):
    st.title(t("report_title"))

    orders = get_owner_orders(user)
    total_orders = len(orders)
    paid_orders = [
        order for order in orders
        if order.get("payment_status") == "Lunas"
    ]
    unpaid_orders = [
        order for order in orders
        if order.get("payment_status") != "Lunas"
    ]
    completed_revenue = sum(
        float(order.get("total", 0) or 0)
        for order in orders
        if order.get("status") == "Selesai"
        and order.get("payment_status") == "Lunas"
    )

    col1, col2 = st.columns(2)
    col1.metric(t("total_orders"), total_orders)
    col2.metric(t("paid_orders"), len(paid_orders))

    col3, col4 = st.columns(2)
    col3.metric(t("unpaid_orders"), len(unpaid_orders))
    col4.metric(t("revenue_completed"), format_rupiah(completed_revenue))

    st.subheader(t("owner_orders"))
    if orders:
        show_manage_orders(orders)
    else:
        st.info(t("no_orders"))


def page_owner_profile(user):
    st.title(t("profile"))

    with st.form("owner_profile_form"):
        name = st.text_input(
            t("profile_name"),
            value=user.get("name", ""),
        )
        st.text_input(
            t("email"),
            value=user.get("email", ""),
            disabled=True,
        )
        save_clicked = st.form_submit_button(t("save_profile"))

    if save_clicked:
        if not name.strip():
            st.error(t("required_fields"))
        else:
            all_users = get_users()
            for stored_user in all_users:
                if str(stored_user.get("id")) == str(user.get("id")):
                    stored_user["name"] = name.strip()
                    user["name"] = name.strip()
                    break

            save_users(all_users)
            st.success(t("profile_saved"))
            st.rerun()
#=========================================================
# NAVIGASI UTAMA
# =========================================================

def main():
    user = current_user()

    if not user:
        page_auth()
        return

    # Akun lama dengan role selain Customer diarahkan sebagai Pemilik.
    if user.get("role") != "Customer":
        user["role"] = "Pemilik"

    with st.sidebar:
        st.markdown(
            """
            <div class="laundry-brand">
                <span class="laundry-logo">🧺</span>
                <span class="laundry-brand-name">LaundrLink</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write(f"{t('hello')}, {user.get('name', '')}")
        language_selector()

        if user.get("role") == "Customer":
            menu_items = [
                t("search_laundry"),
                t("my_orders"),
                t("profile"),
            ]
        else:
            menu_items = [
                t("owner_dashboard"),
                t("owner_orders"),
                t("report_title"),
                t("manage_laundry"),
                t("payment_settings"),
                t("profile"),
            ]

        selected_menu = st.radio(
            t("menu"),
            menu_items,
            key="main_navigation",
            label_visibility="collapsed",
        )

        if st.button(t("logout"), use_container_width=True):
            logout()

    if user.get("role") == "Customer":
        if selected_menu == t("search_laundry"):
            page_customer_search(user)
        elif selected_menu == t("my_orders"):
            page_customer_orders(user)
        elif selected_menu == t("profile"):
            page_customer_profile(user)

    else:
        if selected_menu == t("owner_dashboard"):
            page_owner_dashboard(user)
        elif selected_menu == t("owner_orders"):
            page_owner_dashboard(user)
        elif selected_menu == t("report_title"):
            page_owner_report(user)
        elif selected_menu == t("manage_laundry"):
            page_owner_manage_laundry(user)
        elif selected_menu == t("payment_settings"):
            page_owner_payment_settings(user)
        elif selected_menu == t("profile"):
            page_owner_profile(user)


if __name__ == "__main__":
    main()


