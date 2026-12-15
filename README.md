# Video Promosi Akhir Tahun 2026: Pak Su Den (Mandi Bunga + Sauna)

**Status: PREVIEW v3, untuk semakan & kelulusan pihak Pak Su Den. Belum render akhir.**

v2 (atas permintaan klien): video lebih kaya, dan kini menunjukkan lelaki **baru keluar dari sauna** dan **mandi dalam tab kelopak / jakuzi**, dengan badan yang tidak berbaju ditutup blur berjejak pada setiap bingkai (wajah tidak diubah). v3: susunan teks dan UI dikemaskan (semua teks berpusat pada satu paksi tengah, sari kata seimbang, kad kelayakan terapis, saiz teks minimum 28 px). v1 dan v2 dikekalkan dalam `preview/` untuk perbandingan.

| | |
|---|---|
| ▶️ Preview | `preview/PakSuDen_Promo_AkhirTahun2026_PREVIEW_v3.mp4` (57.0 s · 1080×1920 · 30 fps · H.264) |
| 🖼️ Thumbnail | `preview/thumbnail_v3_B_harga.jpg` (disyorkan), `thumbnail_v3_A_hook.jpg`, `thumbnail_v3_C_tarikh.jpg`, `thumbnail_v3_D_sauna.jpg` |
| 📝 Sari kata | `docs/subtitles.srt` |
| 📄 Laporan | `docs/01_analisis_bahan_mentah.md` · `docs/02_storyboard_timeline.md` · `docs/03_laporan_aurat_privasi.md` · `docs/04_thumbnail_caption_qc.md` |
| 🎬 Projek boleh sunting | `pakSuDen-promo/` (HyperFrames) |

## Perlu keputusan / bahan daripada Pak Su Den sebelum render akhir
1. **Muzik latar berlesen komersial.** Belum dimasukkan (`docs/02…` §2.4).
2. **Sahkan nama rasmi & alamat:** “Akademik/Akademi”, “Tradisional/Holistik”, “22G/22” (`docs/01…` §1.4).
3. **Dengar VO:** sebutan “Disember”, dan “Khas untuk” vs “Terbuka untuk”. Jika mahu skrip penuh (termasuk “Dah penat bekerja…”, “terapis berpengalaman…”, “Jangan lepaskan peluang…”), jana semula VO ElevenLabs dengan skrip penuh (≤ 50 s), dan saya akan selaraskan semula masa.
4. **Fail video asal beresolusi tinggi** (bukan versi mampatan WhatsApp) untuk ketajaman lebih baik.
5. **Kebenaran bertulis lelaki dalam rakaman sauna & tab** (wajahnya kelihatan) dan terapis yang tangannya muncul. Tanpa kebenaran lelaki tersebut, video v2 tidak patut disiarkan.

## Menyunting & render semula
Keperluan: Node.js ≥ 22.19, FFmpeg, Chrome.

```bash
cd pakSuDen-promo
npx --yes hyperframes@0.10.43 preview          # Studio: sunting dalam pelayar
npx --yes hyperframes@0.10.43 check --safe-zone tiktok
npx --yes hyperframes@0.10.43 render --quality delivery -o ../final/PakSuDen_Promo_AkhirTahun2026.mp4
```

- Teks yang mudah ditukar (nombor WhatsApp, harga, tarikh) ada di `index.html` (`data-composition-variables`) dan dalam setiap fail `compositions/s*.html`.
- Masa VO: tag `<audio id="vo1…vo7">` dalam `index.html`. Selepas menukar masa VO, jalankan `python3 tools/build_captions.py` untuk menjana semula sari kata dan SRT.
- Klip footage dihasilkan daripada fail Drive asal oleh `tools/prep_media.sh <folder-fail-asal> <folder-model-mediapipe>`. Klip lelaki tidak berbaju diblur dahulu oleh `tools/blur_body.py` (MediaPipe `pose_landmarker_heavy.task` + `selfie_multiclass_256x256.tflite`). Fail asal tidak pernah diubah. Rakaman asal yang belum diblur **tidak** disimpan dalam repositori ini; hanya versi yang sudah diblur.
