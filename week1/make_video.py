import cv2
import numpy as np

out = cv2.VideoWriter("week1/sample.mp4", cv2.VideoWriter_fourcc(*"mp4v"), 30, (640, 480))
for i in range(150):
    frame = np.full((480, 640, 3), (i, 100, 180), dtype=np.uint8)
    out.write(frame)
out.release()
print("sample.mp4 ban gaya!")