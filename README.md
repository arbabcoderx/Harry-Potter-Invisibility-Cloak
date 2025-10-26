# 🪄 Harry Potter Invisibility Cloak using OpenCV

A fun and magical **Computer Vision** project inspired by *Harry Potter’s Invisibility Cloak!*  
Using **Python** and **OpenCV**, this program detects a specific color (red by default) in the webcam feed and replaces it with the pre-captured background — making the person appear invisible, just like in the wizarding world!

---

## 🚀 How It Works
1. The program first captures several frames of the **background** (without you in the frame).  
2. When you appear wearing a **red cloak**, it detects the red regions in each frame using **HSV color detection**.  
3. The detected cloak area is replaced with the stored background, creating an *invisible cloak effect*.  
4. The combined frame is shown in real time and also saved as a video file.

---

## 🧩 Technologies Used
- **Python 3**
- **OpenCV (cv2)**
- **NumPy**

---

## ⚙️ Setup Instructions

### 1️⃣ Install Dependencies
Open your terminal (or Anaconda Prompt) and run:
```bash
pip install opencv-python numpy
```

---

### 2️⃣ How to Use
1. **Run the Python file**:
   ```bash
   python Invisibility_cloak.py
   ```
2. The camera will open — **do not appear in front of it yet**.  
   Wait **3–5 seconds** for the background to be captured automatically.  
3. After that, **come into the frame** wearing a **red cloak (or red cloth)**.  
   The areas covered by the red cloth will turn invisible, revealing the background.  
4. To **exit**, press the **Q** key on your keyboard.  
5. The output video will be saved as:
   ```
   output.avi
   ```
   You can open it using **VLC Media Player** or any other universal video player.

---

## 📁 Output
- The processed video showing the invisibility effect will be saved automatically as `output.avi`.  
- You’ll also see the live effect in a window titled:  
  **"Harry Potter Invisibility Cloak 🧥✨"**

---

## 🧠 Applications
- Movie visual effects (VFX)
- Virtual backgrounds in video conferencing
- Object removal or camouflage
- AR (Augmented Reality) filters
- Real-time background substitution

---

## 📂 Project Structure
```
📁 Harry-Potter-Invisibility-Cloak
 ┣ 📜 Invisibility_cloak.py
 ┣ 📜 output.avi
 ┣ 📜 README.md
 ┗ 📜 requirements.txt
```

---

## 🧑‍💻 Author
**Arbab Abdul Basit**  
Inspired by the magical world of *Harry Potter*, blending imagination with **Computer Vision**.  
*“Turning wizardry into reality through code.”*

---

## 🏷️ Tags
`#Python` `#OpenCV` `#ComputerVision` `#AI` `#ImageProcessing` `#HarryPotter` `#InvisibilityCloak`
