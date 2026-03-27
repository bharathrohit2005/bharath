import cv2
import numpy as np

# Choose color to detect: "red", "blue", "green"
COLOR = "red"

# Counter variables
count = 0
object_inside = False

# Open webcam
cap = cv2.VideoCapture(0)

# ROI coordinates
roi_x1, roi_y1 = 200, 150
roi_x2, roi_y2 = 450, 350

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Flip for mirror effect
    frame = cv2.flip(frame, 1)

    # Convert to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define color ranges
    if COLOR == "red":
        lower1 = np.array([0, 120, 70])
        upper1 = np.array([10, 255, 255])
        lower2 = np.array([170,120,70])
        upper2 = np.array([180,255,255])
        
        mask1 = cv2.inRange(hsv, lower1, upper1)
        mask2 = cv2.inRange(hsv, lower2, upper2)
        mask = mask1 + mask2

    elif COLOR == "blue":
        lower = np.array([100,150,0])
        upper = np.array([140,255,255])
        mask = cv2.inRange(hsv, lower, upper)

    elif COLOR == "green":
        lower = np.array([40,70,70])
        upper = np.array([80,255,255])
        mask = cv2.inRange(hsv, lower, upper)

    # Find contours
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    detected = False

    for cnt in contours:
        area = cv2.contourArea(cnt)

        if area > 1500:
            x, y, w, h = cv2.boundingRect(cnt)
            cx = x + w // 2
            cy = y + h // 2

            # Draw detection box
            cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
            cv2.circle(frame, (cx,cy), 5, (255,0,0), -1)

            # Check if inside ROI
            if roi_x1 < cx < roi_x2 and roi_y1 < cy < roi_y2:
                detected = True

    # Entry / Exit logic
    if detected and not object_inside:
        object_inside = True

    elif not detected and object_inside:
        object_inside = False
        count += 1

    # Draw ROI
    cv2.rectangle(frame, (roi_x1, roi_y1), (roi_x2, roi_y2), (0,0,255), 2)

    # Display counter
    cv2.putText(frame, f"Count: {count}", (20,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.putText(frame, f"Color: {COLOR}", (20,80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)

    cv2.imshow("Color Trigger Counter", frame)

    key = cv2.waitKey(1)
    if key == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()