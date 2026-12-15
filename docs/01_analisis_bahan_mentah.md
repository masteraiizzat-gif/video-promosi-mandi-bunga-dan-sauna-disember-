# 1. Analisis Bahan Mentah (Google Drive)

**Folder sumber:** `1TE9vDJoMwOkg1fJsHkUwvOeE9CDkdWlb` (11 fail)
**Tarikh semakan:** 14 Disember 2026
**Kaedah:** Kesemua 11 fail dimuat turun sebagai salinan (fail asal di Drive tidak diubah, dipindah atau dipadam). Setiap video disemak menggunakan helaian kontak bertanda masa (1 bingkai/saat, dan 2–8 bingkai/saat untuk julat calon). Audio dalam setiap video ditranskripsi (Whisper `medium`, Bahasa Melayu).

## 1.1 Inventori fail

| # | Fail asal (Drive) | Jenis | Spesifikasi | Kandungan | Keputusan |
|---|---|---|---|---|---|
| 1 | `WhatsApp Image 2026-06-24 at 13.36.42.jpeg` | Logo | 1034×526 | Logo **Pak Su Den** (“Bukan Sekadar Rawatan”) dan logo **Academy Pak Su Den** | ✅ Digunakan (dipotong, tidak diubah warna/bentuk) |
| 2 | `WhatsApp Image 2026-12-13 at 22.19.34.jpeg` | Poster promosi | 1024×1280 | Poster Promosi Akhir Tahun 2026 (RM200 → RM175, 24–27 Dis 2026, WhatsApp) | 🔎 Rujukan maklumat sahaja – tidak dipaparkan (lihat 1.4) |
| 3 | `WhatsApp Image 2026-12-14 at 8.05.13 PM.jpeg` | Foto | 960×1280 | Bakul rotan berisi kelopak mawar kuning/merah jambu + mangkuk limau purut, dipegang di tepi tab mandi | ✅ Digunakan (Babak 3) |
| 4 | `WhatsApp Video 2026-12-14 at 8.05.14 PM.mp4` | Video | 576×768 potret, 50.2 s | Tab mandi kosong; tangan terapis (lengan baju hitam panjang) menabur kelopak bunga | ✅ Bahan utama (Babak 1, 2, 3, 7) |
| 5 | `WhatsApp Video 2026-12-14 at 8.05.14 PM (2).mp4` | Video | 576×768 potret, 8.6 s | Pan kamera atas air mandian penuh kelopak bunga, tiada orang | ✅ Digunakan (latar Babak 5, kabur) |
| 6 | `WhatsApp Video 2026-12-14 at 8.05.15 PM.mp4` | Video | 480×640 potret, 15.2 s | 0–4.2 s: kabin sauna kayu kosong. **4.4 s ke atas: lelaki berdada terdedah, bertuala sahaja** | ✅ v2: 0.0–4.1 s (kabin kosong) **dan 5.5–11.4 s (lelaki keluar sauna) dengan blur badan** |
| 7 | `WhatsApp Video 2026-12-14 at 19.36.28.mp4` | Video (suntingan kasar) | 576×1024, 20.9 s | 0–6 s kelopak dalam air; 6.6–10.2 s kabin sauna; **11–15 s lelaki berdada terdedah dalam tab**; 15.9–20.9 s poster | ⚠️ Hanya 2.8–4.6 s dan 6.75–10.25 s digunakan; audio tidak digunakan |
| 8 | `WhatsApp Video 2026-12-14 at 6.31.58 PM.mp4` | Video | 768×576, 5.9 s | **Lelaki berdada terdedah dalam jakuzi, menggosok dada** | ❌ Masih ditolak dalam v2 (gerakan menggosok dada tidak sesuai untuk iklan) |
| 9 | `WhatsApp Video 2026-12-14 at 6.32.02 PM.mp4` | Video | 1024×576, 19.9 s | **Lelaki berdada terdedah berbaring dalam jakuzi berbuih** | ✅ v2: 0.2–4.6 s dan 15.0–19.8 s, kulit badan bawah dagu diblur |
| 10 | `WhatsApp Video 2026-12-14 at 6.32.04 PM.mp4` | Video | 768×576, 10.3 s | **Lelaki berdada/belakang terdedah dalam tab** | ✅ v2: 4.4–10.2 s (duduk dalam tab kelopak) dengan blur dada & badan; 0–3.6 s (belakang terdedah) tidak digunakan |
| 11 | `ElevenLabs_audio_elevenlabs-v4_Korang tahu tak_2026-12-14T12_01_00.mp3` | Voice-over | 28.2 s, mono | VO lelaki Bahasa Melayu (skrip dipendekkan – lihat 1.3) | ✅ Digunakan, dipecah kepada 7 baris |

## 1.2 Penilaian kualiti teknikal

- **Resolusi rendah:** semua video ialah fail termampat WhatsApp (480p–576p). Untuk 1080×1920 ia telah dinaikkan skala 2.5–3× (lanczos) dengan penyahbisingan dan penajaman ringan. Hasilnya bersih tetapi agak lembut. **Untuk render akhir, mohon fail asal daripada telefon** (hantar sebagai *Document* di WhatsApp, atau muat naik terus ke Drive) supaya ketajaman meningkat.
- **Gegaran:** `19.36.28.mp4` dan `8.05.15 PM.mp4` dipegang tangan dan sedikit bergegar, jadi kedua-duanya distabilkan (vid.stab).
- **Cahaya:** ruang mandi sedikit kekuningan/gelap, jadi pendedahan dan imbangan putih dibetulkan. Sauna diberi gred hangat (amber), mandi bunga diberi gred lembut (floral).
- **Audio rakaman (v2):** bunyi buih jakuzi daripada `6.32.02 PM.mp4` (15.0–19.8 s, tiada percakapan) digunakan sebagai bunyi suasana perlahan di bawah syot tab mandi.
- **Audio rakaman:** `8.05.14 PM.mp4` mengandungi suara “Ya, tuang di sini, tuang di sini” (1.6–5.7 s), dan `19.36.28.mp4` mengandungi audio yang tidak diketahui sumbernya (kemungkinan muzik). Selain bunyi buih jakuzi di atas, tiada audio rakaman digunakan.

## 1.3 Transkripsi voice-over (ElevenLabs, 28.2 s)

> Korang tahu tak, hujung tahun ni masa terbaik untuk manjakan diri. / Jom nikmati mandi bunga bersama sauna di Pak Su Den. / Harga asal RM200, kini hanya RM175 sahaja. / Promosi 4 hari, 24 hingga 27 Disember. / Khas untuk lelaki dan wanita. / Jom tempah slot sekarang di Akademik dan Pusat Rawatan Tradisional dan Komplementari Pak Su Den, Permas Jaya, Johor Bahru. / Pak Su Den, bukan sekadar rawatan.

Masa setiap perkataan ada dalam `pakSuDen-promo/tools/vo_words_raw.json`.

**Perbezaan berbanding skrip rasmi (Bahagian 8):**
- Tiada: *“Dah penat bekerja sepanjang tahun? Jom luangkan sedikit masa untuk diri sendiri.”*
- Tiada: *“…bersama terapis yang berpengalaman dan terlatih.”* (dipaparkan sebagai teks di Babak 6)
- Tiada: *“Jangan lepaskan peluang istimewa ini!”* (dipaparkan sebagai teks di Babak 7)
- *“Terbuka untuk lelaki dan wanita”* disebut sebagai **“Khas/Has untuk…”**. Sila dengar dan sahkan.
- Transkripsi automatik mengeja **“Desember”**. Sila dengar dan sahkan sebutan ialah *Disember* (Malaysia), bukan sebutan Indonesia.

Harga, tarikh, pakej dan ajakan tempahan kesemuanya ada dalam VO. ✅

## 1.4 Percanggahan maklumat yang perlu disahkan

| Perkara | Brief rasmi | Poster di Drive | Logo | Digunakan dalam video |
|---|---|---|---|---|
| Nama | Akademi**k** & Pusat Rawatan **Tradisional** & Komplementari Pak Su Den | Akademi & Pusat Rawatan **Holistik** & Komplementari Pak Su Den | “Pusat Rawatan Terapi Urut Tradisional” | Ikut brief |
| Alamat | **22G**, Jalan Permas 15/1… 81750 Masai, Johor Bahru | **22,** Jalan Permas 15/1… Masai, Johor | – | Ikut brief |

Nota: dalam Bahasa Melayu, *Akademi* = academy, manakala *Akademik* = academic. VO juga menyebut “Akademik”. Sila sahkan ejaan rasmi berdaftar.

Poster (fail #2) mengandungi visual sauna kaca dan kolam bunga batu yang **tidak sepadan dengan premis sebenar** dalam rakaman, dan kelihatan seperti imej janaan AI/stok. Ia tidak dipaparkan dalam video supaya tidak mengelirukan pelanggan tentang kemudahan sebenar.
