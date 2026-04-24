import cv2
import mediapipe as mp
import os
import time
import sys
import subprocess
import signal

# Cek OS
IS_MAC = sys.platform == "darwin"

# Import pygame hanya jika di Windows (atau jika Mac ingin mencoba fallback)
try:
    import pygame
    HAS_PYGAME = True
except ImportError:
    HAS_PYGAME = False

# Configuration
# Path video relatif terhadap script ini
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VIDEO_PATH = os.path.join(os.path.dirname(BASE_DIR), "kicauw-mania.mp4")

# Initialize Audio based on OS
if not IS_MAC and HAS_PYGAME:
    pygame.mixer.init()

# Initialize Mediapipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

def main():
    cap = cv2.VideoCapture(0)
    cap_kicau = cv2.VideoCapture(VIDEO_PATH)
    
    if not cap.isOpened() or not cap_kicau.isOpened():
        print(f"Error: Kamera atau File Video tidak ditemukan di {VIDEO_PATH}")
        return

    fps = cap_kicau.get(cv2.CAP_PROP_FPS)
    if fps == 0: fps = 30
    delay = int(1000 / fps)

    print(f"--- KICAU MANIA SMART MODE ({'macOS' if IS_MAC else 'Windows'}) ---")
    
    audio_process = None # Untuk Mac (afplay)
    audio_paused = False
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

        trigger_active = False
        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark
            nose = landmarks[mp_pose.PoseLandmark.NOSE]
            right_wrist = landmarks[mp_pose.PoseLandmark.RIGHT_WRIST]
            left_wrist = landmarks[mp_pose.PoseLandmark.LEFT_WRIST]
            
            threshold_y = nose.y + 0.05
            trigger_active = (right_wrist.visibility > 0.5 and right_wrist.y < threshold_y) or \
                             (left_wrist.visibility > 0.5 and left_wrist.y < threshold_y)

            threshold_px = int(threshold_y * h)
            cv2.line(image, (0, threshold_px), (w, threshold_px), (255, 0, 0), 2)
            mp_draw.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        cv2.imshow('Detector', image)

        # LOGIKA AUDIO & VIDEO
        if trigger_active:
            # --- START / RESUME AUDIO ---
            if not is_playing:
                if IS_MAC:
                    if audio_process is None:
                        audio_process = subprocess.Popen(["afplay", VIDEO_PATH], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    elif audio_paused:
                        os.kill(audio_process.pid, signal.SIGCONT)
                        audio_paused = False
                elif HAS_PYGAME:
                    if not video_started:
                        pygame.mixer.music.load(VIDEO_PATH)
                        pygame.mixer.music.play()
                        video_started = True
                    else:
                        pygame.mixer.music.unpause()
                is_playing = True
            
            # --- TAMPILKAN VIDEO ---
            ret_k, frame_k = cap_kicau.read()
            if not ret_k:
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
            # --- PAUSE AUDIO ---
            if is_playing:
                if IS_MAC and audio_process:
                    os.kill(audio_process.pid, signal.SIGSTOP)
                    audio_paused = True
                elif HAS_PYGAME:
                    pygame.mixer.music.pause()
                is_playing = False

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
