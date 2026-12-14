# 2. Storyboard, Rakaman Dipilih & Timeline Penyuntingan

**Spesifikasi preview:** 1080×1920 (9:16) · 30 fps · H.264 High + AAC 48 kHz · **57.0 s** · kelantangan bersepadu −15.0 LUFS (sasaran media sosial −16 hingga −14)
**Alat:** HyperFrames 0.10.43 (komposisi HTML + GSAP, render bingkai demi bingkai) + FFmpeg (gred warna, stabilisasi, slow-motion)

## 2.1 Rakaman dipilih dengan timestamp asal

| Klip projek | Fail asal | Julat asal digunakan | Rawatan | Babak |
|---|---|---|---|---|
| `hook_petal_drop` | `WhatsApp Video 2026-12-14 at 8.05.14 PM.mp4` | 15.15–16.00 s | Slow-motion 0.5× (interpolasi gerakan), gred floral | 1 |
| `hook_sauna` | `WhatsApp Video 2026-12-14 at 19.36.28.mp4` | 6.85–8.15 s | Stabil, gred hangat | 1 |
| `hook_petal_pov` | `WhatsApp Video 2026-12-14 at 19.36.28.mp4` | 2.80–4.60 s | Stabil, gred floral | 1 |
| `bath_full_bg` | `WhatsApp Video 2026-12-14 at 8.05.14 PM.mp4` | 39.9–46.1 s | Kabur + digelapkan (latar) | 2 |
| `bath_sprinkle_a` | `WhatsApp Video 2026-12-14 at 8.05.14 PM.mp4` | 13.6–17.0 s | Gred floral | 3 |
| Foto bakul | `WhatsApp Image 2026-12-14 at 8.05.13 PM.jpeg` | – | Ken Burns perlahan | 3 |
| `bath_sprinkle_b` | `WhatsApp Video 2026-12-14 at 8.05.14 PM.mp4` | 33.6–36.1 s | Gred floral | 3 |
| `sauna_a` | `WhatsApp Video 2026-12-14 at 19.36.28.mp4` | 6.75–10.25 s | Stabil, gred hangat | 4 |
| `sauna_b` | `WhatsApp Video 2026-12-14 at 8.05.15 PM.mp4` | 0.10–4.10 s | Stabil, gred hangat | 4 |
| `petals_pan_bg` | `WhatsApp Video 2026-12-14 at 8.05.14 PM (2).mp4` | 0.4–8.0 s | Stabil, kabur + digelapkan (latar) | 5 |
| `sauna_b_bg` | `WhatsApp Video 2026-12-14 at 8.05.15 PM.mp4` | 0.0–4.0 s (0.5×) | Kabur + digelapkan (latar) | 6 |
| `bath_full` | `WhatsApp Video 2026-12-14 at 8.05.14 PM.mp4` | 40.0–47.0 s | Gred floral | 7 |
| Logo | `WhatsApp Image 2026-06-24 at 13.36.42.jpeg` | – | Dipotong sahaja, atas kad putih | 2, 8 |

Skrip yang menghasilkan semua klip di atas daripada fail asal: `pakSuDen-promo/tools/prep_media.sh`.

## 2.2 Storyboard & timeline

| Babak | Masa | Visual | Teks/animasi | Voice-over (masa sebenar) | SFX |
|---|---|---|---|---|---|
| **1 · Hook** | 0.0–4.8 | Montaj 3 syot: tangan menabur kelopak (slow-mo) → kabin sauna keemasan → kelopak atas air. Kilatan emas pada setiap potongan, kelopak terapung | “Promosi Akhir Tahun · **KORANG TAHU TAK?**” (sudah ada pada bingkai 0, jadi sesuai sebagai thumbnail) → “DAH SAMPAI MASA **MANJAKAN DIRI!**” (emas 3D) | 0.30–4.90 “Korang tahu tak, hujung tahun ni masa terbaik untuk manjakan diri.” | Bass impact (0.0), whoosh ×2 pada potongan |
| **2 · Pengenalan** | 4.8–11.0 | Latar navy + rakaman mandian kabur, habuk emas | Logo Pak Su Den & Academy Pak Su Den muncul atas kad putih berbingkai emas dengan sapuan cahaya → reben “PROMOSI AKHIR TAHUN 2026” → “PAKEJ **MANDI BUNGA** + SAUNA” | 7.00–10.30 “Jom nikmati mandi bunga bersama sauna di Pak Su Den.” (MANDI BUNGA muncul pada perkataan *mandi*, SAUNA pada *sauna*) | Whoosh sinematik, impact logo, sparkle, pop reben |
| **3 · Mandi Bunga** | 11.0–19.0 | Tangan terapis (berlengan panjang) menabur kelopak → foto bakul kelopak & limau purut → taburan kelopak. Dissolve putih lembut, riak air | Kicker “MANDI BUNGA” · *Relaks* → *Segarkan Diri* → *Nikmati Ketenangan* (serif italik) | – | Chime, sparkle, chime |
| **4 · Sauna** | 19.0–26.5 | Kabin sauna kayu sebenar (kosong), dua sudut. Cahaya amber “bernafas” dan zarah hangat naik perlahan (tiada wap, kerana kabin ini jenis kering) | Kicker “SAUNA” · REHATKAN **TUBUH** → TENANGKAN **FIKIRAN** | – | Whoosh sinematik, sparkle, chime |
| **5 · Big Price Reveal** | 26.5–34.5 | Navy + sinaran emas berputar, letupan zarah emas | “HARGA ASAL **RM200**” → garisan merah memotong → **RM175** (emas 3D, skala besar) → reben merah **SAHAJA!** → “JIMAT **RM25**” | 27.00–31.58 “Harga asal RM200, kini hanya RM175 sahaja.” (RM175 tepat pada perkataan *RM175*, 29.34 s) | Pop, whoosh (garisan), **riser → bass impact** (29.34), sparkle (sapuan cahaya), pop |
| **6 · Tarikh** | 34.5–42.5 | Navy + latar sauna kabur | Kalendar “DISEMBER 2026”, 4 petak hari menyala satu demi satu: 24 / 25 / 26 / 27 (Hari 1–4, tiada jam undur) · **4 HARI SAHAJA!** · 24–27 DISEMBER 2026 · “UNTUK LELAKI & WANITA” · ✓ Terapis berpengalaman & terlatih · ✓ Mempunyai persijilan berkaitan | 35.00–38.88 “Promosi 4 hari, 24 hingga 27 Disember.” · 39.30–41.22 “Khas untuk lelaki dan wanita.” | Pop kalendar, ping/pop setiap hari, pop, ping |
| **7 · Call to Action** | 42.5–49.5 | Rakaman bilik mandi bunga sebenar (premis) | “JANGAN LEPASKAN PELUANG!” · **TEMPAH SLOT SEKARANG!** · butang hijau WhatsApp **011-5446 0013** berdenyut ×3 · “Klik & tempah melalui WhatsApp sekarang” | 42.80–49.60 “Jom tempah slot sekarang di Akademik dan Pusat Rawatan Tradisional dan Komplementari Pak Su Den, Permas Jaya, Johor Bahru.” | Whoosh sinematik, notifikasi lembut (44.5) |
| **8 · Penutup Jenama** | 49.5–57.0 | Kad navy berbingkai emas | Dua logo · AKADEMIK & PUSAT RAWATAN TRADISIONAL & KOMPLEMENTARI **PAK SU DEN** · alamat penuh · WhatsApp 011-5446 0013 · RM175 SAHAJA · 24–27 DISEMBER 2026 · *“Bukan Sekadar Rawatan”* (sapuan cahaya) | 50.60–53.20 “Pak Su Den, bukan sekadar rawatan.” | Whoosh, impact logo, chime tagline |

VO tamat pada **53.2 s** (syarat: sebelum 55 s ✅). Paparan akhir yang lengkap kekal ±5 s untuk membaca alamat dan nombor.

## 2.3 Lapisan timeline (HyperFrames)

| Lorong | Kandungan |
|---|---|
| 1 | 8 babak (`compositions/s1-hook.html` … `s8-closing.html`) |
| 2 | Sari kata (`compositions/captions.html`, 19 kumpulan) |
| 10 | Voice-over: `assets/audio/voiceover.wav` dipotong kepada 7 klip `vo1`–`vo7` |
| 11 | **Muzik: kosong** (tempat disediakan, lihat nota di bawah) |
| 12–15 | 37 kesan bunyi (Pixabay Content License, boleh guna komersial: `assets/sfx/CREDITS.md`) |

## 2.4 Muzik latar: belum dimasukkan

Brief meminta muzik instrumental berlesen komersial. Persekitaran kerja ini tidak mempunyai akses kepada perpustakaan muzik berlesen, dan saya tidak menjana muzik sendiri kerana status lesennya tidak jelas untuk iklan. Akibatnya preview ini mempunyai **jeda senyap** pada 13.1–14.6 s, 20.8–22.5 s, 24.4–26.5 s, 32.2–34.5 s dan 53.4–57.0 s (Babak 3–4 tidak mempunyai VO).

Cara memasukkan muzik: letak fail di `pakSuDen-promo/assets/audio/music.mp3`, buang komen pada baris `<audio id="music" …>` dalam `index.html` (volume 0.14 di bawah VO, fade-out 2 s), kemudian render semula. Konsep yang dicadangkan: *Luxury Spa Ambient + Modern Cinematic*, 85–95 BPM, intro bertenaga, pertengahan tenang, dan “drop” pada 29.3 s (harga RM175).
