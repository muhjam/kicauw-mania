# 🐦 Kicauw Mania AI Detector

Project Computer Vision sederhana menggunakan Python, OpenCV, dan MediaPipe untuk mendeteksi pose "Kicau Mania" dan menjadikannya sebagai kontrol pemutar video otomatis (*Puppet Mode*).

---

## ✨ Fitur Utama
- **Puppet Playback:** Video hanya akan berlanjut jika Anda melakukan gerakan (tangan diangkat).
- **Auto-Pause & Freeze:** Jika tangan diturunkan, video dan suara akan berhenti seketika di titik terakhir (*freeze*).
- **Dual Window Display:** Jendela kamera detector dan jendela video pop-up dipisahkan untuk pengalaman yang lebih baik.
- **Sync Audio:** Menggunakan `afplay` (macOS internal) untuk sinkronisasi suara yang presisi.

---

## 🛠️ Persyaratan Sistem
Pastikan Anda memiliki hal-hal berikut:
- **macOS** (Project ini dioptimalkan untuk macOS).
- **Python 3.9+**
- **Webcam aktif.**

---

## 🚀 Cara Instalasi

1. **Clone Repository:**
   ```bash
   git clone https://github.com/muhjam/kicauw-mania.git
   cd kicauw-mania
   ```

2. **Install Dependensi:**
   Gunakan `pip` untuk menginstal library Computer Vision yang dibutuhkan:
   ```bash
   pip3 install opencv-python mediapipe
   ```

3. **Siapkan Aset Video:**
   Pastikan Anda memiliki file video bernama **`kicauw-mania.mp4`** di root folder project ini.

---

## 🎮 Cara Menjalankan

Masuk ke folder detector dan jalankan script utamanya:

```bash
cd kicau-detector
python3 index.py
```

### Cara Bermain:
- **Angkat Tangan:** Angkat salah satu tangan (kanan/kiri) hingga melewati garis biru di layar (setinggi dagu/leher).
- **Gerak Terus:** Tetap pertahankan posisi tangan untuk melanjutkan putaran video.
- **Turunkan Tangan:** Video akan langsung dijeda (*pause*) otomatis.

---

## 📂 Struktur Project
- `kicau-detector/`
  - `index.py`: Script logika utama Computer Vision (Python).
  - `index.tsx`: Placeholder komponen web.
- `kicauw-mania.mp4`: Aset video (Wajib disediakan user).
- `prompt.md`: Dokumentasi prompt AI yang digunakan untuk membangun project ini.
- `README.md`: Dokumentasi utama project.

---

## 📝 Prompt yang Digunakan
Jika ingin mengembangkan project serupa dari nol, Anda bisa menggunakan prompt berikut:

> *"Bantu saya buatkan project Computer Vision sederhana pakai Python (OpenCV & Mediapipe). Logikanya: tampilkan kamera utama dengan garis pemicu di area leher. Jika tangan user diangkat melewati garis itu, putar sebuah video @kicauw-mania.mp4 secara progresif di jendela baru berserta suaranya. Bila tangan diturunkan, video dan suaranya harus PAUSE (freeze) di titik terakhir, dan lanjut lagi (RESUME) jika tangan diangkat kembali."*

---

Dibuat dengan ❤️ oleh **muhjam**
