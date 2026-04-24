import cv2
import mediapipe as mp
import os
import time
import sys
import subprocess
import signal

# Cek OS
IS_MAC = sys.platform == "darwin"

try:
    import pygame
    HAS_PYGAME = True
except ImportError:
    HAS_PYGAME = False

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VIDEO_PATH = os.path.join(os.path.dirname(BASE_DIR), "kicauw-mania.mp4")

if not IS_MAC and HAS_PYGAME:
    pygame.mixer.init()

# Gunakan model default (1) agar tidak download internet
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(
    static_image_mode=False,
    min_detection_confidence=0.5, 
    min_tracking_confidence=0.5
)
mp_draw = mp.solutions.drawing_utils

def main():
    cap = cv2.VideoCapture(0)
    cap_kicau = cv2.VideoCapture(VIDEO_PATH)
    
    if not cap.isOpened() or not cap_kicau.isOpened():
        print(f"Error: Kamera atau File Video tidak ditemukan.")
        return

    # Ambil FPS asli video
    fps = cap_kicau.get(cv2.CAP_PROP_FPS)
    if fps <= 0: fps = 30
    delay = int(1000 / fps)

    print(f"--- KICAU MANIA SMOOTH MODE ---")
    
    audio_process = None
    audio_paused = False
    is_playing = False
    results = None

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            continue

        image = cv2.flip(image, 1)
        h, w, _ = image.shape
        
        # Deteksi pose setiap frame agar SMOOTH (dengan resize kecil agar ringan)
        small_image = cv2.resize(image, (320, 240))
        rgb_image = cv2.cvtColor(small_image, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb_image)

        trigger_active = False
        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark
            nose_y = landmarks[mp_pose.PoseLandmark.NOSE].y
            right_wrist = landmarks[mp_pose.PoseLandmark.RIGHT_WRIST]
            left_wrist = landmarks[mp_pose.PoseLandmark.LEFT_WRIST]
            
            # Garis pemicu (Mulut/Dagu)
            threshold_y = nose_y + 0.05
            trigger_active = (right_wrist.visibility > 0.5 and right_wrist.y < threshold_y) or \
                             (left_wrist.visibility > 0.5 and left_wrist.y < threshold_y)

            # Gambar visual di jendela Detector
            threshold_px = int(threshold_y * h)
            cv2.line(image, (0, threshold_px), (w, threshold_px), (255, 0, 0), 2)
            mp_draw.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        cv2.imshow('Detector', image)

        # LOGIKA AUDIO & VIDEO
        if trigger_active:
            if not is_playing:
                if IS_MAC:
                    if audio_process is None:
                        audio_process = subprocess.Popen(["afplay", VIDEO_PATH], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    elif audio_paused:
                        os.kill(audio_process.pid, signal.SIGCONT)
                        audio_paused = False
                elif HAS_PYGAME:
                    if not pygame.mixer.music.get_busy():
                        pygame.mixer.music.load(VIDEO_PATH)
                        pygame.mixer.music.play()
                    else:
                        pygame.mixer.music.unpause()
                is_playing = True
            
            # Baca frame video
            ret_k, frame_k = cap_kicau.read()
            current_frame_pos = cap_kicau.get(cv2.CAP_PROP_POS_FRAMES)
            
            # LOOPING 30 DETIK: Balik ke awal jika sudah 30 detik atau video habis
            if not ret_k or current_frame_pos > (30 * fps):
                cap_kicau.set(cv2.CAP_PROP_POS_FRAMES, 0)
                if IS_MAC and audio_process:
                    audio_process.terminate()
                    audio_process = subprocess.Popen(["afplay", VIDEO_PATH], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                elif HAS_PYGAME:
                    pygame.mixer.music.play()
                ret_k, frame_k = cap_kicau.read()
            
            if ret_k:
                cv2.imshow('Kicau Mania Video', frame_k)
        else:
            if is_playing:
                if IS_MAC and audio_process:
                    os.kill(audio_process.pid, signal.SIGSTOP)
                    audio_paused = True
                elif HAS_PYGAME:
                    pygame.mixer.music.pause()
                is_playing = False

        # Gunakan delay sesuai FPS video agar kecepatan normal
        if cv2.waitKey(delay) & 0xFF == ord('q'):
            break

    cap.release()
    cap_kicau.release()
    if IS_MAC and audio_process:
        audio_process.terminate()
    elif HAS_PYGAME:
        pygame.mixer.music.stop()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
