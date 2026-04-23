import cv2
import mediapipe as mp
import os
import time
import sys

# Kita gunakan pygame untuk audio yang cross-platform (Mac & Windows)
try:
    import pygame
except ImportError:
    print("Error: Library 'pygame' belum terinstall.")
    print("Silakan jalankan: pip install pygame")
    sys.exit()

# Configuration
VIDEO_PATH = "/Users/jamjam/Desktop/kicau-mania/kicauw-mania.mp4"

# Initialize Pygame Mixer untuk Audio
pygame.mixer.init()

# Initialize Mediapipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

def main():
    # Initialize Main Camera
    cap = cv2.VideoCapture(0)
    # Initialize Kicau Video
    cap_kicau = cv2.VideoCapture(VIDEO_PATH)
    
    if not cap.isOpened() or not cap_kicau.isOpened():
        print("Error: Kamera atau File Video tidak bisa dibuka.")
        print(f"Pastikan file ada di: {VIDEO_PATH}")
        return

    # Ambil FPS video untuk sinkronisasi kecepatan
    fps = cap_kicau.get(cv2.CAP_PROP_FPS)
    if fps == 0: fps = 30
    delay = int(1000 / fps)

    print("--- KICAU MANIA UNIVERSAL MODE ---")
    print("Mendukung Windows & macOS | Gaya = Play | Berhenti = Pause")
    
    audio_loaded = False
    is_playing = False
    video_started = False

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            continue

        image = cv2.flip(image, 1)
        h, w, _ = image.shape
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb_image)

        # Kondisi Trigger
        trigger_active = False
        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark
            nose = landmarks[mp_pose.PoseLandmark.NOSE]
            right_wrist = landmarks[mp_pose.PoseLandmark.RIGHT_WRIST]
            left_wrist = landmarks[mp_pose.PoseLandmark.LEFT_WRIST]
            
            # Garis pemicu (Mulut/Dagu)
            threshold_y = nose.y + 0.05
            trigger_active = (right_wrist.visibility > 0.5 and right_wrist.y < threshold_y) or \
                             (left_wrist.visibility > 0.5 and left_wrist.y < threshold_y)

            # Gambar visual di jendela Detector
            threshold_px = int(threshold_y * h)
            cv2.line(image, (0, threshold_px), (w, threshold_px), (255, 0, 0), 2)
            mp_draw.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        # Tampilkan Jendela Detector
        status = "!!! KICAU ACTIVE !!!" if trigger_active else "Pose Kicau Mania untuk Play!"
        color = (0, 255, 0) if trigger_active else (0, 255, 255)
        cv2.putText(image, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        cv2.imshow('Detector', image)

        # LOGIKA PLAY / PAUSE (Universal)
        if trigger_active:
            # 1. Handle Audio START / RESUME
            if not video_started:
                try:
                    pygame.mixer.music.load(VIDEO_PATH)
                    pygame.mixer.music.play()
                    video_started = True
                    is_playing = True
                    cv2.namedWindow('Kicau Mania Video', cv2.WINDOW_AUTOSIZE)
                except Exception as e:
                    print(f"Gagal memutar audio: {e}")
            elif not is_playing:
                pygame.mixer.music.unpause()
                is_playing = True
            
            # 2. Baca Frame & Tampilkan
            ret_k, frame_k = cap_kicau.read()
            if not ret_k:
                # Loop Video & Audio
                cap_kicau.set(cv2.CAP_PROP_POS_FRAMES, 0)
                pygame.mixer.music.play()
                ret_k, frame_k = cap_kicau.read()
            
            if ret_k:
                cv2.imshow('Kicau Mania Video', frame_k)
        else:
            # 1. Handle Audio PAUSE
            if is_playing:
                pygame.mixer.music.pause()
                is_playing = False
            
            # 2. Jendela Video Tetap Ada (Freeze)
            pass

        if cv2.waitKey(delay) & 0xFF == ord('q'):
            break

    cap.release()
    cap_kicau.release()
    pygame.mixer.music.stop()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
