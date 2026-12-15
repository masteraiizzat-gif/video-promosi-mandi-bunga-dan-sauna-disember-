# 4. Cadangan Thumbnail, Caption Post & Semakan Kualiti

## 4.1 Cadangan thumbnail (fail dalam `preview/`)

| Pilihan | Fail (v3) | Bila digunakan |
|---|---|---|
| **B · Harga (disyorkan)** | `thumbnail_v3_B_harga.jpg` | RM200 dipotong, **RM175 SAHAJA!**, JIMAT RM25 + jalur rakaman sauna di bawah. Paling jelas untuk jualan |
| A · Hook | `thumbnail_v3_A_hook.jpg` | Bingkai pertama: “KORANG TAHU TAK?” atas tangan menabur kelopak |
| C · Tarikh | `thumbnail_v3_C_tarikh.jpg` | Kalendar 24–27 Disember + “4 HARI SAHAJA!” |
| D · Selepas sauna (baharu) | `thumbnail_v3_D_sauna.jpg` | Lelaki keluar sauna bertuala (badan diblur) + “TENANGKAN FIKIRAN”. Gunakan **hanya selepas kebenaran beliau diperoleh** |

Thumbnail v1 dan v2 dikekalkan untuk perbandingan.

Semua teks thumbnail berada dalam zon selamat 9:16 (tidak dilindungi butang TikTok/Reels).

## 4.2 Cadangan caption post (pautan tempahan diletakkan di sini kerana pautan dalam video tidak boleh diklik)

> ✨ PROMOSI AKHIR TAHUN 2026 ✨
> Pakej Mandi Bunga + Sauna: ~~RM200~~ **RM175 SAHAJA!** (Jimat RM25)
> 📅 24–27 Disember 2026 (4 hari sahaja)
> 👫 Untuk lelaki & wanita · Terapis berpengalaman, terlatih & mempunyai persijilan berkaitan
> 📍 22G, Jalan Permas 15/1, Bandar Baru Permas Jaya, 81750 Masai, Johor Bahru, Johor
> 📲 Tempah slot: http://www.wasap.my/+601154460013/saya_mahu_urutadmin
> WhatsApp: 011-5446 0013
> Pak Su Den, *Bukan Sekadar Rawatan*.
> #PakSuDen #MandiBunga #Sauna #PermasJaya #JohorBahru #PromosiAkhirTahun

## 4.3 Senarai semakan kualiti (Bahagian 14)

| Perkara | Status | Bukti |
|---|---|---|
| Durasi < 60 s (sasaran 50–59 s) | ✅ 57.0 s (v3) | ffprobe |
| 1080×1920, 30 fps, MP4 H.264 | ✅ | ffprobe: h264 High, yuv420p, 30/1 |
| Semua aurat ditutup, visual sopan | ✅ v2: badan lelaki tidak berbaju ditutup blur berjejak setiap bingkai, wajah tidak diubah. ⚠️ Perlukan kebenaran lelaki tersebut | `03_laporan_aurat_privasi.md` |
| Harga asal RM200 | ✅ | Babak 5 + VO |
| Harga promosi RM175 | ✅ | Babak 5, 8 + VO |
| Jimat RM25 | ✅ | Babak 5 |
| Tarikh 24–27 Disember 2026 | ✅ | Babak 6, 8 |
| Nama pusat rawatan | ⚠️ Ikut brief, **perlu disahkan** (Akademi/Akademik, Tradisional/Holistik) | `01_…md` §1.4 |
| Alamat penuh | ⚠️ Ikut brief (22G), **poster tertulis “22,”**, perlu disahkan | `01_…md` §1.4 |
| WhatsApp 011-5446 0013 | ✅ | Babak 7, 8 |
| Logo rasmi tidak diubah | ✅ Dipotong sahaja, dipaparkan atas latar putih asal | |
| VO Bahasa Melayu Malaysia | ⚠️ Perlu didengar manusia: sebutan “Disember” dan “Khas/Terbuka” | `01_…md` §1.3 |
| VO tamat sebelum 55 s | ✅ 53.2 s | |
| Subtitle tepat & sepadan audio | ✅ Masa per perkataan daripada transkripsi, ejaan dibetulkan (Pak Su Den, Permas Jaya, Disember) | `subtitles.srt` |
| Teks tidak dipotong UI TikTok/Reels | ✅ `hyperframes check --safe-zone tiktok`: lulus tanpa amaran zon selamat (v3) | |
| Susunan teks kemas (v3) | ✅ Semua teks berpusat pada paksi x = 540; di bawah y 840 kandungan dalam lajur 300–780; sari kata dipusatkan & dibalut seimbang; saiz teks bacaan ≥ 28 px; kad penutup sengaja rata kiri | snapshot setiap babak |
| Tiada dakwaan perubatan | ✅ | |
| Tiada visual AI yang mengelirukan | ✅ Tiada visual AI digunakan | |
| Kelantangan audio | ✅ −15.0 LUFS bersepadu | ebur128 |
| Muzik latar berlesen | ❌ **Belum** (v2 ada bunyi buih jakuzi daripada rakaman asal). Perlukan trek berlesen daripada pihak Pak Su Den | `02_…md` §2.4 |
| Ketajaman HD | ⚠️ Sumber 480–576p dinaikkan skala. Perlukan fail asal untuk render akhir | `01_…md` §1.2 |

Bunyi dan masa SFX telah **diukur** (onset/peak setiap fail dan kelantangan render), **bukan didengar** oleh telinga manusia. Sila dengar preview sebelum lulus.
