import React from 'react';

/**
 * Kicau Mania Computer Vision Project
 * 
 * Note: Logic utama berada di file index.py karena menggunakan Python.
 * Framework: MediaPipe + OpenCV
 */
const KicauManiaDetector: React.FC = () => {
    return (
        <div className="p-6 max-w-2xl mx-auto bg-white rounded-xl shadow-md space-y-4">
            <h1 className="text-2xl font-bold text-blue-600">Kicauw Mania CV Detector</h1>
            <p className="text-gray-600">
                Project ini menggunakan Python untuk mendeteksi pose "Kicau Mania" (tangan di atas kepala).
                Ketika terdeteksi, video <strong>kicauw-mania.mp4</strong> akan diputar otomatis.
            </p>
            <div className="bg-gray-100 p-4 rounded-md">
                <h2 className="font-semibold mb-2">Cara Menjalankan:</h2>
                <pre className="text-sm code">
                    pip install opencv-python mediapipe{"\n"}
                    python index.py
                </pre>
            </div>
        </div>
    );
};

export default KicauManiaDetector;
