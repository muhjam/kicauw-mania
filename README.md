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

## 🧰 Tools yang Digunakan
- **PRISMLens**
- **Antigravity**

---

## 🚀 Cara Instalasi

1. **Clone Repository:**
   ```bash
   git clone https://github.com/muhjam/kicauw-mania.git
   cd kicauw-mania
   ```

2. **Install Dependensi:**
   Jalankan perintah ini di terminal/command prompt:
   ```bash
   pip install opencv-python mediapipe pygame
   ```

3. **Siapkan Aset Video:**
   Pastikan Anda memiliki file video bernama **`kicauw-mania.mp4`** di root folder project ini.

---

## 🎮 Cara Menjalankan

Masuk ke folder detector dan jalankan script utamanya:

```bash
cd kicau-detector
python index.py
```
*(Gunakan `python3` jika perintah `python` tidak ditemukan di Mac Anda)*.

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
