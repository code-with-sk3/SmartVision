
import cv2

# Open the laptop's default webcam
camera = cv2.VideoCapture(0)

# Check whether the webcam is available
if not camera.isOpened():
    print("Error: Could not access the webcam.")
    exit()

print("Webcam started successfully!")
print("Press Q to close the webcam window.")

while True:
    # Read a frame from the webcam
    success, frame = camera.read()

    if not success:
        print("Error: Could not read webcam frame.")
        break

    # Display the live video
    cv2.imshow("SmartVision - Webcam Test", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release webcam resources
camera.release()
cv2.destroyAllWindows()

print("Webcam closed successfully.")
