#!/usr/bin/env python
# coding: utf-8

# In[1]:


import cv2
import numpy as np
import time

print("Starting camera... please wait 3–5 seconds.")
cap = cv2.VideoCapture(0)
time.sleep(2)

# Capture multiple background frames and average them
background_frames = []
for i in range(60):
    ret, bg = cap.read()
    if ret:
        bg = np.flip(bg, axis=1)   # flip horizontally (mirror view)
        background_frames.append(bg)

# Take average of background frames for smoother background
background = np.mean(background_frames, axis=0).astype(np.uint8)
print("Background captured successfully!")

# Video writer setup — saving as AVI for full compatibility
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output.avi', fourcc, 20.0, (640, 480))

# Main loop
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = np.flip(frame, axis=1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # === Color range for RED cloth ===
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    # Create mask to detect red color
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask = mask1 + mask2

    # Remove noise and smooth mask
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=1)

    # Invert mask (to get parts without cloak)
    mask_inv = cv2.bitwise_not(mask)

    # Segment the current frame and background
    res1 = cv2.bitwise_and(frame, frame, mask=mask_inv)
    res2 = cv2.bitwise_and(background, background, mask=mask)

    # Combine both images
    final = cv2.addWeighted(res1, 1, res2, 1, 0)

    # Display the result
    cv2.imshow("Harry Potter Invisibility Cloak 🧥✨", final)

    # Save the frame to output video
    out.write(final)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Exiting...")
        break

# Release everything
cap.release()
out.release()
cv2.destroyAllWindows()
cv2.waitKey(1)
print("✅ Camera released successfully. Video saved as 'output.avi'.")



# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:






# In[ ]:





# In[ ]:





