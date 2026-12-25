---
name: video-cerita-roblox-3d
description: Membuat paket produksi video cerita vertikal bergaya animasi 3D Roblox berbahasa Indonesia (naskah narator, storyboard per shot, prompt visual, caption satu kata). Gunakan setiap kali pengguna minta video cerita Roblox, dongeng 3D untuk TikTok/Shorts/Reels, "cerita ada peri/kota ajaib", caption satu kata, atau meniru gaya storytelling seperti ini.
---

# Video cerita 3D gaya Roblox

Video 9:16 (720x1280, 30 fps), sekitar 3 menit, satu narator, gambar mengikuti narasi hampir kata per kata.
Data ukur dan peta shot ada di `references/analisis-gaya.md`; baca saat menyusun storyboard.

Tiru gayanya, bukan isinya: buat tokoh, dunia, nama, logo, dan cerita baru.

## Alur kerja
1. Tanyakan premis hanya jika belum ada. Default durasi 3 menit, atau ikuti permintaan.
2. Tulis naskah, lalu storyboard, lalu prompt visual, lalu caption.
3. Serahkan naskah, tabel storyboard (waktu, narasi, visual, kamera, efek), dan file caption.

## Naskah
- Narator orang pertama, lampau, tenang tapi padat: "Di kota ini ada ... Namun ada satu aturan."
- Sekitar 2,5-3 kata per detik (kira-kira 450-520 kata untuk 3 menit).
- Struktur (persentase durasi):
  - 0-11%: dunia, sosok ajaib raksasa, satu aturan, hukuman bila dilanggar.
  - 11-20%: contoh warga dengan permintaan konyol (humor).
  - 20-40%: tokoh sahabat punya cara mengakali aturan, lalu gagal dan terkena hukuman.
  - 40-57%: narator menyelidiki ke tempat rahasia dan menemukan bukti skala besar.
  - 57-86%: celah aturan ditemukan, narator memakai permintaannya dengan cerdik.
  - 86-93%: semua dipulihkan.
  - 93-100%: akibat bagi sosok ajaib dan punchline ringan.

## Visual
- Warga: avatar balok bergaya Roblox dengan wajah 2D ekspresif.
- Sosok ajaib: karakter 3D halus ala film animasi, jauh lebih besar dari warga. Kontras dua gaya ini adalah ciri utama.
- Dunia terang: langit biru pekat, lantai lavender/merah muda, bangunan pastel bertema permen, gunung putih.
- Tempat rahasia: gelap dan hangat, karpet marun, rak kaca berbingkai emas, lampu gantung, simetris satu titik hilang.
- Subjek di tengah; sisakan area caption di sekitar 78% tinggi layar.
- Pembuka: low angle di belakang kerumunan, kaki raksasa di depan, lalu kamera mundur/mendongak sampai seluruh sosok terlihat.

## Kamera dan edit
- Hard cut saja; tanpa dissolve atau wipe.
- Rata-rata 5-6 detik per shot (median 4,7). Shot panjang (10-20 detik) diisi gerak kamera dan aksi beruntun.
- Kamera hampir selalu bergerak: push-in, pull-back, tilt, follow dari belakang.
- Perubahan wujud: sinar atau cincin spiral, bola cahaya menutupi tokoh, percikan belah ketupat, wujud baru.
- Momen emosi: close-up wajah dengan push-in pelan.

## Caption
Satu kata per tampilan, HURUF KAPITAL, putih, bayangan/garis tepi gelap tipis, font sans geometris tebal (mirip Poppins Bold), tengah, pusat di y=78%. Ganti kata dengan potongan langsung.

`python scripts/buat_caption.py kata.txt caption.ass`
Format `kata.txt`: `mulai_detik selesai_detik kata` per baris (ambil dari transkripsi voiceover).
Tanpa waktu per kata: `python scripts/buat_caption.py naskah.txt caption.ass --durasi 180` (waktu perkiraan, sesuaikan lagi).
Tempel: `ffmpeg -i video.mp4 -vf ass=caption.ass -c:a copy hasil.mp4`

## Prompt visual (templat)
`vertical 9:16, stylized 3D render, blocky Roblox-style townspeople, [aksi], giant smooth animated-film [sosok] towering behind, pastel candy town, deep blue sky, [sudut kamera], subject centered, no text`
Ulangi deskripsi tokoh persis sama di setiap shot agar konsisten.

## Audio
Narasi terus-menerus tanpa jeda panjang. Sumber sangat keras (-7,4 LUFS); untuk karya baru disarankan sekitar -14 LUFS.
Jenis suara, musik, dan efek suara belum dianalisis; tanyakan preferensi pengguna.
