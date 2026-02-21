import cv2
import time
import numpy as np

def check_camera():
    # Use CAP_V4L2 for better compatibility on Linux/Ubuntu Server
    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
    
    if not cap.isOpened():
        print("CRITICAL: Could not open camera. Check ribbon cable connection.")
        return

    print("Camera opened. Waiting 2 seconds for auto-exposure to stabilize...")
    time.sleep(2)

    # Capture 5 frames and keep the last one (flushes the buffer)
    for i in range(5):
        ret, frame = cap.read()

    if ret and frame is not None:
        # Check if the image is actually just black
        # np.mean(frame) will be 0.0 if every pixel is black
        brightness = np.mean(frame)
        
        filename = "verify.jpg"
        cv2.imwrite(filename, frame)
        
        print(f"Frame captured and saved as {filename}")
        print(f"Average Brightness: {brightness:.2f}")

        if brightness < 2.0:
            print("WARNING: The image is almost perfectly black. Is the lens cap on?")
        elif brightness > 250:
            print("WARNING: The image is pure white. Is it overexposed or facing a direct light?")
        else:
            print("SUCCESS: Camera seems to be capturing light correctly!")
    else:
        print("ERROR: Successfully opened camera but failed to read a frame.")

    cap.release()

if __name__ == "__main__":
    check_camera()