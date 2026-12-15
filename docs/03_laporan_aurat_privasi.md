# 3. Laporan Semakan Aurat & Privasi

**Prinsip:** Penjagaan aurat dan privasi mengatasi semua pertimbangan kreatif (Bahagian 5 brief).
**Kaedah:** Semua 7 video disemak bingkai demi bingkai pada julat yang dipilih (2–8 bingkai/saat). Bingkai pertama dan terakhir setiap klip yang digunakan, serta setiap sempadan babak, disemak dalam render akhir. Bingkai pertama video (thumbnail) juga disemak.

## 3.0 Perubahan v2 atas arahan pihak Pak Su Den

Selepas preview v1, pihak Pak Su Den meminta: *“lelaki yang tidak berbaju itu boleh blurkan bahagian yang patut, nampakkan ia baru keluar dari sauna dan mandi di dalam tub juga.”* Arahan ini menggantikan larangan dalam brief asal (§5) untuk rakaman lelaki tidak berbaju. Pendekatan v2:

- **Blur berjejak, bukan blur ringan.** `pakSuDen-promo/tools/blur_body.py` menjejak pose badan (MediaPipe Pose) dan kulit (MediaPipe segmentasi) pada **setiap bingkai**, kemudian menutup bahu–dada–perut–pinggang dengan kaca kabur tebal (gabungan dua blur Gaussian besar). Topeng dikembangkan, diambil maksimum ±3 bingkai (supaya tiada “kebocoran” sebingkai semasa bergerak) dan dilembutkan di tepi.
- **Wajah tidak diubah.** Kawasan wajah sentiasa dikecualikan daripada blur (syarat “jangan mengubah wajah asal”).
- **Kawasan pusat–lutut** sudah tertutup oleh tuala (sauna) atau air/buih (tab); blur tetap dilanjutkan ke kawasan ini.
- **Disemak:** helaian 20 bingkai bagi setiap klip yang diblur, kemudian setiap babak dalam render (lihat 3.2). Satu kebocoran ditemui pada percubaan pertama (dada kelihatan apabila lelaki dalam tab berpaling ke kanan, 6.5–10 s) dan dibaiki dengan panel dada yang mengikut kedudukan wajah sebelum render.
- **Masih ditolak:** `6.31.58 PM.mp4` (menggosok dada, tidak sesuai), `6.32.04 PM.mp4` 0–3.6 s (belakang terdedah, kamera dekat), `8.05.15 PM.mp4` 11.4–15 s (syot dekat badan).

## 3.1 Rakaman yang DITOLAK

| Fail | Sebab | Tindakan (v2) |
|---|---|---|
| `6.31.58 PM.mp4` (keseluruhan) | Lelaki tidak berbaju menggosok dada dalam jakuzi | Masih dibuang |
| `6.32.02 PM.mp4` | Lelaki tidak berbaju berbaring dalam jakuzi berbuih | **Digunakan** 0.2–4.6 s & 15.0–19.8 s, kulit bawah dagu diblur. Bahagian lain dibuang |
| `6.32.04 PM.mp4` | Lelaki tidak berbaju dalam tab kelopak | **Digunakan** 4.4–10.2 s dengan blur dada & badan. 0–3.6 s (belakang terdedah) dibuang |
| `8.05.15 PM.mp4` dari 4.4 s | Lelaki berdada terdedah, bertuala, keluar dari sauna | **Digunakan** 5.5–11.4 s dengan blur badan. 11.4–15 s (syot dekat) dibuang |
| `19.36.28.mp4` 11–15 s | Lelaki tidak berbaju dalam tab | Tidak digunakan (syot sama dalam `6.32.04 PM.mp4` lebih jelas) |
| `19.36.28.mp4` dari 10.37 s | Pintu sauna terbuka dengan seseorang di dalam | Tidak digunakan |

Blur yang digunakan ialah blur berat yang menjejak badan pada setiap bingkai, bukan blur ringan statik.

## 3.2 Semakan setiap babak

| Babak | Individu dalam bingkai | Aurat | Privasi / boleh dikenal pasti | Status |
|---|---|---|---|---|
| 1 · Hook | Tangan terapis berlengan panjang; lelaki dalam tab kelopak (2.6–3.7 s) | Badan diblur, bawah pinggang dalam air | **Wajah lelaki kelihatan** | ✅ Lulus (perlu kebenaran) |
| 2 · Pengenalan | Jalur bawah: tab kelopak; lelaki dalam tab; lelaki keluar sauna | Badan diblur | Wajah kelihatan | ✅ Lulus (perlu kebenaran) |
| 3 · Mandi Bunga | Tangan terapis; lelaki duduk dalam tab kelopak; lelaki berbaring dalam jakuzi | Badan diblur / tertutup buih, kulit bawah dagu diblur | Wajah kelihatan | ✅ Lulus (perlu kebenaran) |
| 4 · Sauna | Kabin kosong → **lelaki keluar dari sauna bertuala** → lelaki berbaring dalam jakuzi | Bahu–lutut diblur, tuala menutup pusat–lutut | Wajah kelihatan | ✅ Lulus (perlu kebenaran) |
| 5 · Harga | Jalur bawah: kelopak; lelaki dalam jakuzi; kabin sauna | Tertutup buih + blur | Wajah kelihatan | ✅ Lulus (perlu kebenaran) |
| 6 · Tarikh | Jalur bawah: lelaki dalam tab; kelopak; lelaki keluar sauna. Ikon lelaki & wanita (wanita bertudung) | Badan diblur | Wajah kelihatan | ✅ Lulus (perlu kebenaran) |
| 7 · CTA | Jalur bawah: tangan terapis; lelaki dalam tab; kabin sauna; tab kelopak | Badan diblur | Wajah kelihatan | ✅ Lulus (perlu kebenaran) |
| 8 · Penutup | 3 jubin kecil: lelaki keluar sauna, tab kelopak, lelaki dalam tab | Badan diblur | Wajah kelihatan (kecil) | ✅ Lulus (perlu kebenaran) |
| Thumbnail (bingkai 0) | Tangan berlengan panjang | Tertutup | – | ✅ Lulus |
| Pantulan cermin / transisi | Pintu kaca sauna: tiada pantulan badan yang tidak diblur. Transisi ialah kilatan/dissolve warna | – | – | ✅ Lulus |

## 3.3 Visual janaan AI

**Tiada** visual janaan AI digunakan. Kelopak terapung, habuk emas dan zarah hangat ialah grafik hiasan ringkas (bentuk CSS), bukan imej manusia atau premis.

## 3.4 Perkara untuk tindakan pihak Pak Su Den

1. **Kebenaran (WAJIB sebelum disiarkan):** lelaki dalam rakaman sauna & tab **boleh dikenal pasti dari wajahnya**. Dapatkan kebenaran bertulis beliau untuk rakaman ini (separa berpakaian, walaupun diblur) digunakan dalam iklan awam. Jika tiada kebenaran, beritahu saya: saya boleh blur wajah juga, atau kembali kepada versi v1 tanpa beliau. Kebenaran terapis yang tangannya muncul (Babak 1, 3, 7) juga perlu disahkan.
2. **Semak blur sendiri:** tonton preview v2 pada skrin penuh. Blur dijana secara automatik dan disemak pada sampel bingkai; jika ada bingkai yang masih menampakkan kulit yang patut ditutup, beritahu masa (saat) dan saya akan besarkan topeng.
3. **Rakaman tambahan (pilihan):** brief mencadangkan terapis profesional (Babak 6) dan ruang penerimaan (Babak 7). Tiada rakaman sedemikian dalam folder. Jika mahu, rakam terapis lengkap beruniform sopan/bertudung, dan kaunter penerimaan, dalam format menegak 1080p+. Saya akan masukkan.
4. **Dakwaan:** video tidak membuat sebarang dakwaan perubatan. Teks “terapis berpengalaman & terlatih / mempunyai persijilan berkaitan” diambil daripada brief. Pastikan sijil boleh ditunjukkan jika diminta.
