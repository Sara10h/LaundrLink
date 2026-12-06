# LaundrLink (Streamlit) — dengan akun & peran

    pip install -r requirements.txt
    streamlit run app.py

## Peran & akses
| Peran | Cara daftar | Dashboard yang bisa dibuka |
|---|---|---|
| Pelanggan | bebas (nama, username, kata sandi) | Cari Laundry, Pesanan Saya (hanya pesanannya sendiri) |
| Staf | pilih laundry + **kode staf** dari pemilik | Antrean proses (hanya laundry-nya) |
| Pemilik | pilih laundry + **kode pemilik** | Dashboard pemilik (hanya laundry-nya) + kode pendaftaran staf |

Akun demo (kata sandi `demo123`): `pelanggan`, `staf` (Kilau Laundry), `pemilik` (Kilau Laundry).
Kode demo: staf `STAF-<ID LAUNDRY>` (mis. `STAF-KILAU`), pemilik `OWNER-<ID LAUNDRY>` (mis. `OWNER-KILAU`).
Pemilik bisa membuat kode staf baru dari dashboard-nya.
**Ganti kode pemilik di `Store._seed()` dan hapus akun demo sebelum dipakai sungguhan.**

## Data
Akun, pesanan, dan pengaturan laundry disimpan bersama untuk semua pengguna di `data/laundrlink.json`
(kata sandi di-hash PBKDF2). Lokasi bisa diubah lewat env `LAUNDRLINK_DB`.
Di Streamlit Community Cloud file ini hilang saat app restart/redeploy; untuk produksi pakai database (Supabase/Postgres).
Login berlaku per tab browser: refresh halaman = masuk ulang.
