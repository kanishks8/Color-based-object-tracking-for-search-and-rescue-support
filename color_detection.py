import cv2
import numpy as np

# Replace with the path to your drone video file
video_path = 'C:\\Users\\Kanishk S\\Desktop\\video1.mp4'

# Define the colors to track in HSV
color_ranges = {
    'yellow': {
        'lower': np.array([20, 100, 100]),  # Example values for yellow
        'upper': np.array([30, 255, 255]),
        'color': (0, 255, 255)  # BGR Yellow
    },
    'red': {
        'lower': np.array([160, 100, 100]),  # Example values for red
        'upper': np.array([180, 255, 255]),
        'color': (0, 0, 255)  # BGR Red
    },
    'green': {
        'lower': np.array([33, 90, 100]),   # Example values for green
        'upper': np.array([85, 255, 255]),
        'color': (0, 255, 0)  # BGR Green
    }
}

# Create a VideoCapture object
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video file.")
    exit()

# Get FPS of the video to sync playback speed
fps = cap.get(cv2.CAP_PROP_FPS)
delay = int(1000 / fps) if fps > 0 else 30  # fallback to ~30 FPS

while True:
    ret, frame = cap.read()

    if not ret:
        # If end of video, reset to first frame
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    # Convert the frame to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Loop through each color you want to track
    for color_name, values in color_ranges.items():
        # Create a mask for the current color
        mask = cv2.inRange(hsv, values['lower'], values['upper'])

        # Morphological operations to clean up the mask
        kernel = np.ones((5, 5), "uint8")
        mask = cv2.erode(mask, kernel, iterations=1)
        mask = cv2.dilate(mask, kernel, iterations=1)

        # Find contours in the mask
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 100:
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), values['color'], 2)
                cv2.putText(frame, color_name, (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, values['color'], 2)

    # Show the frame
    cv2.imshow('Multi-Color Tracking', frame)

    # Wait according to FPS delay
    key = cv2.waitKey(delay) & 0xFF
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
