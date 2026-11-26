# Vitalis sebagai PWA

Berkas di folder ini adalah aplikasi web yang bisa dipasang di layar utama dan berjalan offline.

## Isi
- `index.html`: aplikasi (satu berkas, sudah memuat CSS dan JS).
- `manifest.webmanifest`: nama, ikon, warna, mode layar penuh.
- `sw.js`: service worker (offline dan pembaruan).
- `icons/`: ikon SVG dan PNG.
- `serve.py`: server lokal untuk mencoba, tanpa internet.

## Mencoba di komputer
`python3 serve.py` lalu buka http://localhost:8080. Pasang lewat ikon pasang di bilah alamat Chrome atau Edge, atau lewat Saya, Atur, Pasang aplikasi.

## Mencoba di ponsel Android
1. Aktifkan Opsi pengembang dan Debugging USB, sambungkan kabel.
2. Di komputer: `python3 serve.py` dan `adb reverse tcp:8080 tcp:8080`
3. Di Chrome ponsel buka http://localhost:8080, lalu Pasang aplikasi.

Lewat Wi-Fi (alamat IP biasa) halaman tidak dapat dipasang karena bukan https. Untuk dipakai tanpa kabel, unggah isi folder ini ke hosting statis https yang Anda pilih. Semua berkas relatif, jadi bisa ditaruh di folder mana pun.

## iPhone
Buka lewat alamat https di Safari, ketuk Bagikan, lalu Tambahkan ke Layar Utama.

## Pembaruan
Setiap build mengubah `sw.js`. Saat Anda membuka aplikasi lagi, muncul pemberitahuan "Versi baru tersedia" dengan tombol Perbarui.

## Penting
Data tersimpan di penyimpanan peramban untuk alamat itu. Memindahkan ke alamat lain atau menghapus data situs akan mengosongkan data. Simpan cadangan secara berkala (Saya, Atur).
