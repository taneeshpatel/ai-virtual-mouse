# 🖐️ AI Virtual Mouse: Advanced Touchless UI

A state-of-the-art Computer Vision application that allows you to control your computer's mouse cursor and perform complex OS interactions (clicking, right-clicking, dragging, and scrolling) using hand gestures in mid-air.

Built as part of the **Bring Your Own Project (BYOP)** capstone for the Computer Vision course.

---

## 🎯 Features & Gestures

This project tracks your hand movements using an AI model and translates them into smooth cursor actions:

* 🖱️ **Move Cursor**: Point your index finger up and move your hand
* 👆 **Left Click**: Pinch your index finger and thumb slightly
* 🖱️ **Right Click**: Pinch your index finger and thumb tightly
* ✋ **Drag & Drop**: Hold a medium pinch and move your hand
* 📜 **Scroll**: Keep index and middle fingers apart and move up/down

---

## ⚙️ How It Works

* **Hand Tracking API**
  Uses the modern `mediapipe.tasks.python.vision` API to detect hand landmarks in real-time.

* **Exponential Smoothing (EMA)**
  Applies smoothing to reduce cursor jitter and ensure stable movement.

* **Rolling Average Gesture Detection**
  Uses a buffer (`pinch_history`) to avoid false clicks and improve gesture reliability.

---

## 🛠️ Setup & Installation

### ✅ Prerequisites

* Python installed (recommended: Python 3.10+)

---

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/ai-virtual-mouse.git
cd ai-virtual-mouse
```

---

### 2️⃣ Install Dependencies

```bash
pip install opencv-python mediapipe pyautogui numpy
```

---

### 3️⃣ Download the AI Model File (IMPORTANT)

Download the required model file from the official MediaPipe source:

👉 https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task

After downloading:

* Rename it to: `hand_landmarker.task` (if needed)
* Place it in the **same folder as `main.py`**

---

### 4️⃣ Run the Application

```bash
python main.py
```

---

## 🎮 How to Exit

* Click on the camera window
* Press **`q`** on your keyboard

---

## 📂 Project Structure

```
ai-virtual-mouse/
│
├── main.py
├── hand_landmarker.task
├── requirements.txt
├── README.md
└── demo.mp4 (optional)
```

---

## 🚀 Future Improvements

* Gesture customization
* Multi-hand support
* Voice + gesture integration
* AR/VR compatibility
* Mobile version

---

## 🤝 Acknowledgments

Developed as part of the **Computer Vision BYOP coursework** at VIT.

---

## 👨‍💻 Author

**Taneesh Patel**
