import cv2
import time
import numpy as np

def test_usb_camera():
    # Try index 0 first, but be ready to try 1 or 2 if this fails
    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
    
    # FORCE MJPEG format - this fixes most 'black screen' issues on USB cams
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
    
    # Set a standard resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not cap.isOpened():
        print("Error: Could not open USB camera.")
        return

    print("Camera initialized. Waiting for sensor...")
    time.sleep(3) # Give Logitech extra time to handshake

    # Read multiple frames to clear the internal buffer
    for _ in range(10):
        ret, frame = cap.read()

    if ret and frame is not None:
        brightness = np.mean(frame)
        cv2.imwrite("usb_verify.jpg", frame)
        print(f"Captured! Brightness: {brightness:.2f}")
        
        if brightness == 0:
            print("Still getting 0.0 brightness. Let's check hardware controls.")
    else:
        print("Failed to retrieve frame.")

    cap.release()

if __name__ == "__main__":
    test_usb_camera()
