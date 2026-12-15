# 2. Storyboard, Rakaman Dipilih & Timeline Penyuntingan

**Versi:** PREVIEW v3. Grid susun atur: satu paksi tengah x = 540 untuk semua teks berpusat; zon atas y 288–840 untuk tajuk; zon bawah y 840–1248 hanya dalam lajur x 300–780 (elak butang TikTok/Reels); sari kata di bawah, berpusat, tepi bawah y 1240. (v2: lebih kaya: rakaman lelaki selepas sauna & dalam tab dengan blur badan, jalur rakaman sebenar dalam setiap babak grafik, light leak, bunyi buih jakuzi)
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
| `man_sauna_exit` | `WhatsApp Video 2026-12-14 at 8.05.15 PM.mp4` | 5.5–11.4 s | **Blur badan berjejak (mod torso)**, gred hangat | 2, 4, 6, 8 |
| `man_tub_sit` | `WhatsApp Video 2026-12-14 at 6.32.04 PM.mp4` | 4.4–10.2 s | **Blur dada & badan (mod tub)**, gred floral | 1, 2, 3, 6, 7, 8 |
| `man_tub_lie_a` | `WhatsApp Video 2026-12-14 at 6.32.02 PM.mp4` | 0.2–4.6 s | **Blur kulit bawah dagu (mod low)**, gred floral | 3, 5 |
| `man_tub_lie_b` | `WhatsApp Video 2026-12-14 at 6.32.02 PM.mp4` | 15.0–19.8 s | **Blur kulit bawah dagu (mod low)**, gred floral | 4 |
| Bunyi buih jakuzi | `WhatsApp Video 2026-12-14 at 6.32.02 PM.mp4` (audio) | 15.0–19.8 s | Penapis + normalisasi −30 LUFS | 3, 4 |
| Logo | `WhatsApp Image 2026-06-24 at 13.36.42.jpeg` | – | Dipotong sahaja, atas kad putih | 2, 8 |

Skrip yang menghasilkan semua klip di atas daripada fail asal: `pakSuDen-promo/tools/prep_media.sh` (memanggil `tools/blur_body.py` untuk klip `man_*`).

## 2.2 Storyboard & timeline

| Babak | Masa | Visual | Teks/animasi | Voice-over (masa sebenar) | SFX |
|---|---|---|---|---|---|
| **1 · Hook** | 0.0–4.8 | Montaj 4 syot pantas: tangan menabur kelopak (slow-mo) → kabin sauna keemasan → **lelaki santai dalam tab kelopak (badan diblur)** → kelopak atas air. Kilatan emas setiap potongan, kelopak terapung | “Promosi Akhir Tahun · **KORANG TAHU TAK?**” (bingkai 0, sesuai thumbnail) → “DAH SAMPAI MASA **MANJAKAN DIRI!**” | 0.30–4.90 “Korang tahu tak, hujung tahun ni masa terbaik untuk manjakan diri.” | Bass impact, whoosh ×3 |
| **2 · Pengenalan** | 4.8–11.0 | Atas: navy + habuk emas. **Jalur bawah rakaman sebenar:** tab kelopak → lelaki dalam tab → lelaki keluar sauna | Logo Pak Su Den & Academy atas kad putih + sapuan cahaya → reben “PROMOSI AKHIR TAHUN 2026” → “PAKEJ **MANDI BUNGA** + SAUNA” | 7.00–10.30 “Jom nikmati mandi bunga bersama sauna di Pak Su Den.” | Whoosh sinematik, impact logo, sparkle, pop |
| **3 · Mandi Bunga** | 11.0–19.0 | Tangan terapis menabur kelopak → foto bakul kelopak & limau purut → **lelaki duduk dalam tab kelopak** → **lelaki berbaring dalam jakuzi berbuih**. Dissolve putih, riak air | Kicker “MANDI BUNGA” · *Relaks* → *Segarkan Diri* → *Nikmati Ketenangan* | – (bunyi buih jakuzi 14.2–19.0) | Chime, sparkle, whoosh, chime |
| **4 · Sauna** | 19.0–26.5 | Kabin sauna kayu → **lelaki keluar dari sauna bertuala, melangkah keluar & berdiri** (21.0–24.9) → **lelaki berehat dalam jakuzi**. Cahaya amber & zarah hangat | Teks di sepertiga bawah (di atas badan yang diblur, wajah bebas): “SAUNA” · REHATKAN **TUBUH** → TENANGKAN **FIKIRAN** | – (bunyi buih 24.9–26.5) | Whoosh sinematik, sparkle, whoosh ×2, chime |
| **5 · Big Price Reveal** | 26.5–34.5 | Navy + sinaran emas berputar, letupan zarah emas. **Jalur bawah:** kelopak → lelaki dalam jakuzi → kabin sauna | “HARGA ASAL **RM200**” → garisan merah → **RM175** (emas 3D) → **SAHAJA!** → “JIMAT **RM25**” | 27.00–31.58 “Harga asal RM200, kini hanya RM175 sahaja.” | Pop, whoosh, **riser → bass impact** (29.34), sparkle, pop |
| **6 · Tarikh** | 34.5–42.5 | Navy + latar sauna kabur. **Jalur bawah:** lelaki dalam tab → kelopak → lelaki selepas sauna | Kalendar DISEMBER 2026, 24 / 25 / 26 / 27 menyala · **4 HARI SAHAJA!** · 24–27 DISEMBER 2026 · UNTUK LELAKI & WANITA · ✓ Terapis berpengalaman & terlatih · ✓ Mempunyai persijilan berkaitan | 35.00–38.88 · 39.30–41.22 | Pop, ping/pop setiap hari, pop, ping |
| **7 · Call to Action** | 42.5–49.5 | Bilik mandi bunga sebenar. **Jalur bawah montaj pantas:** taburan kelopak → lelaki dalam tab → kabin sauna → tab kelopak | “JANGAN LEPASKAN PELUANG!” · **TEMPAH SLOT SEKARANG!** · butang WhatsApp **011-5446 0013** berdenyut | 42.80–49.60 | Whoosh sinematik, notifikasi |
| **8 · Penutup Jenama** | 49.5–57.0 | Kad navy berbingkai emas + **jalur filem 3 jubin rakaman sebenar** (lelaki keluar sauna, tab kelopak, lelaki dalam tab) | Dua logo · nama penuh · alamat · WhatsApp · RM175 SAHAJA · 24–27 DISEMBER 2026 · *“Bukan Sekadar Rawatan”* · “SAUNA • MANDI BUNGA • RELAKS” | 50.60–53.20 | Whoosh, impact logo, chime |

VO tamat pada **53.2 s** (syarat: sebelum 55 s ✅). Paparan akhir yang lengkap kekal ±5 s untuk membaca alamat dan nombor.

## 2.3 Lapisan timeline (HyperFrames)

| Lorong | Kandungan |
|---|---|
| 1 | 8 babak (`compositions/s1-hook.html` … `s8-closing.html`) |
| 2 | Sari kata (`compositions/captions.html`, 19 kumpulan) |
| 3 | Light leak hangat global (`#leak` dalam `index.html`) |
| 10 | Voice-over: `assets/audio/voiceover.wav` dipotong kepada 7 klip `vo1`–`vo7` |
| 11 | **Muzik: kosong** (tempat disediakan, lihat nota di bawah) |
| 12–15 | 2 klip bunyi buih jakuzi + 40 kesan bunyi (Pixabay Content License, boleh guna komersial: `assets/sfx/CREDITS.md`) |

## 2.4 Muzik latar: belum dimasukkan

Brief meminta muzik instrumental berlesen komersial. Persekitaran kerja ini tidak mempunyai akses kepada perpustakaan muzik berlesen, dan saya tidak menjana muzik sendiri kerana status lesennya tidak jelas untuk iklan. Dalam v2, bunyi buih jakuzi (rakaman asal) dan SFX tambahan mengisi sebahagian Babak 3–4, tetapi masih ada bahagian yang sunyi tanpa muzik (terutamanya 19–24 s dan 53–57 s).

Cara memasukkan muzik: letak fail di `pakSuDen-promo/assets/audio/music.mp3`, buang komen pada baris `<audio id="music" …>` dalam `index.html` (volume 0.14 di bawah VO, fade-out 2 s), kemudian render semula. Konsep yang dicadangkan: *Luxury Spa Ambient + Modern Cinematic*, 85–95 BPM, intro bertenaga, pertengahan tenang, dan “drop” pada 29.3 s (harga RM175).
