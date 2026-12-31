# Data libur Indonesia

Repo publik khusus berisi JSON kalender untuk aplikasi Tanggal Merah.

## URL

- Indeks versi: <https://balitax.github.io/libur-indonesia/index.json>
- Data 2026: <https://balitax.github.io/libur-indonesia/2026.json>
- Data 2027: <https://balitax.github.io/libur-indonesia/2027.json>

Aplikasi membaca `index.json` untuk mengetahui versi tiap tahun, lalu mengambil file tahun yang sesuai. Data diperiksa berkala dan bisa diminta ulang dari Setelan.

## Memperbarui data

1. Ubah file tahun, misalnya `2027.json`.
2. Naikkan nilai `versi` di file tersebut dan nilai tahun yang sama di `index.json` agar aplikasi mengunduh perubahan.
3. Jalankan `python3 validate.py` dari root repo.
4. Commit dan push ke branch `main`. GitHub Pages menerbitkan perubahan otomatis.

## Menambah tahun

Salin file tahun sebelumnya ke nama tahun baru, sesuaikan daftar libur dan nilai `tahun`, lalu daftarkan versinya di `index.json`. Periksa data terhadap SKB yang berlaku. Tanggal Idulfitri dan Iduladha yang belum resmi dapat diberi `"tentatif": true`.

Setiap entri berisi `tanggal` dalam format `YYYY-MM-DD`, `nama`, dan `jenis` (`nasional` atau `cuti_bersama`).
