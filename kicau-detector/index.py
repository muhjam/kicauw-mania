import cv2
import mediapipe as mp
import os
import subprocess
import signal
import time

# Configuration
VIDEO_PATH = "/Users/jamjam/Desktop/kicau-mania/kicauw-mania.mp4"

# Initialize Mediapipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

def main():
    cap = cv2.VideoCapture(0)
    cap_kicau = cv2.VideoCapture(VIDEO_PATH)
    
    if not cap.isOpened() or not cap_kicau.isOpened():
        print("Error: Kamera atau File Video tidak bisa dibuka.")
        return

    # Get FPS for correct playback speed
    fps = cap_kicau.get(cv2.CAP_PROP_FPS)
    if fps == 0: fps = 30
    delay = int(1000 / fps)

    print("--- KICAU MANIA PUPPET MODE ---")
    print("Gaya = Play | Berhenti = Pause")
    
    audio_process = None
    audio_paused = False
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
            
            # Garis pemicu (dinaikkan sedikit ke area mulut/dagu)
            threshold_y = nose.y + 0.05
            trigger_active = (right_wrist.visibility > 0.5 and right_wrist.y < threshold_y) or \
                             (left_wrist.visibility > 0.5 and left_wrist.y < threshold_y)

            # Gambar visual di jendela Detector
            threshold_px = int(threshold_y * h)
            cv2.line(image, (0, threshold_px), (w, threshold_px), (255, 0, 0), 2)
            mp_draw.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        # Tampilkan Jendela Detector
        cv2.putText(image, "SIAP MENDETEKSI...", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv2.imshow('Detector', image)

        # LOGIKA PLAY / PAUSE
        if trigger_active:
            # 1. Handle Audio RESUME / START
            if audio_process is None:
                # Start new
                audio_process = subprocess.Popen(["afplay", VIDEO_PATH], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                video_started = True
            elif audio_paused:
                # Resume audio using SIGCONT (Mac/Linux)
                os.kill(audio_process.pid, signal.SIGCONT)
                audio_paused = False
            
            # 2. Baca Frame Video & Tampilkan
            ret_k, frame_k = cap_kicau.read()
            if not ret_k:
                # Loop video
                cap_kicau.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret_k, frame_k = cap_kicau.read()
            
            if ret_k:
                cv2.imshow('Kicau Mania Video', frame_k)
        else:
            # 1. Handle Audio PAUSE
            if audio_process and not audio_paused:
                # Pause audio using SIGSTOP (Mac/Linux)
                os.kill(audio_process.pid, signal.SIGSTOP)
                audio_paused = True
            
            # 2. Jendela Video TETAP TAMPIL (Freeze di frame terakhir)
            # Kita tidak memanggil cap_kicau.read() sehingga frame tidak berubah
            pass

        if cv2.waitKey(delay) & 0xFF == ord('q'):
            break

    cap.release()
    cap_kicau.release()
    if audio_process:
        os.kill(audio_process.pid, signal.SIGTERM) # Kill audio on exit
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
