# 🐦 Kicauw Mania AI Detector

Project Computer Vision universal menggunakan Python, OpenCV, dan MediaPipe untuk mendeteksi pose "Kicau Mania" dan menjadikannya sebagai kontrol pemutar video otomatis (*Puppet Mode*). Project ini mendukung penuh sistem operasi **Windows** dan **macOS**.

---

## ✨ Fitur Utama
- **Universal Support:** Berjalan lancar di **Windows** dan **macOS**.
- **Puppet Playback:** Video hanya akan berlanjut jika Anda melakukan gerakan (tangan diangkat).
- **Auto-Pause & Resume:** Jika tangan diturunkan, video dan suara akan berhenti seketika di titik terakhir (*freeze*).
- **Dual Window Display:** Jendela kamera detector dan jendela video pop-up dipisahkan.
- **Cross-Platform Audio:** Menggunakan library `pygame` untuk sinkronisasi audio yang stabil di berbagai OS.

---

## 🛠️ Persyaratan Sistem
- **Sistem Operasi:** Windows 10/11 atau macOS.
- **Python 3.9+**
- **Webcam aktif.**

---

## 🚀 Cara Instalasi

Pilih perintah sesuai Sistem Operasi Anda:

### **Untuk macOS:**
```bash
pip3 install opencv-python mediapipe pygame
```

### **Untuk Windows:**
```bash
pip install opencv-python mediapipe pygame
```

*Jangan lupa siapkan file video bernama **`kicauw-mania.mp4`** di folder project utama.*

---

## 🎮 Cara Menjalankan

1. Buka Terminal (macOS) atau Command Prompt (Windows).
2. Masuk ke folder project:
   ```bash
   cd kicau-detector
   ```
3. Jalankan script utama:

   **Di macOS:**
   ```bash
   python3 index.py
   ```

   **Di Windows:**
   ```bash
   python index.py
   ```

### Cara Bermain:
- **Angkat Tangan:** Angkat salah satu tangan hingga melewati garis biru di layar (setinggi mulut/dagu).
- **Gerak Terus:** Tetap pertahankan posisi tangan untuk melanjutkan putaran video.
- **Turunkan Tangan:** Video dan suara akan langsung dijeda (*pause*) otomatis.

---

## 📂 Struktur Project
- `kicau-detector/`
  - `index.py`: Script logika utama (Python).
  - `index.tsx`: Placeholder komponen web.
- `kicauw-mania.mp4`: Aset video (Wajib disediakan user).
- `prompt.md`: Dokumentasi prompt AI.
- `README.md`: Dokumentasi utama.

---

Dibuat dengan ❤️ oleh **muhjam**
