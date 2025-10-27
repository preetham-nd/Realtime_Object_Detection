from imutils.video import VideoStream, FPS
import numpy as np
import argparse
import imutils
import time
import cv2

# Argument parser
ap = argparse.ArgumentParser()
ap.add_argument("-p", "--prototxt", required=True, help="Path to Caffe 'deploy' prototxt file")
ap.add_argument("-m", "--model", required=True, help="Path to Caffe pre-trained model")
ap.add_argument("-c", "--confidence", type=float, default=0.2, help="Minimum probability to filter weak predictions")
args = vars(ap.parse_args())

# Initialize the class labels for MobileNet SSD
CLASSES = ["aeroplane", "background", "bicycle", "bird", "boat",
           "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
           "dog", "horse", "motorbike", "person", "pottedplant", "sheep", "train", "tvmonitor", "paper"]

# Assign random colors to each class
COLORS = np.random.uniform(0, 255, size=(len(CLASSES), 3))

# Load the model
print("[INFO] Loading model...")
net = cv2.dnn.readNetFromCaffe(args["prototxt"], args["model"])

# Start video stream
print("[INFO] Starting video stream...")
vs = VideoStream(src=0).start()
time.sleep(2.0)  # Warm-up time
fps = FPS().start()

# Create full-screen window
cv2.namedWindow("Frame", cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty("Frame", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

# Process frames from the video stream
while True:
    # Read frame, resize, and mirror
    frame = vs.read()
    frame = imutils.resize(frame, width=800)  # Resize for better visibility
    frame = cv2.flip(frame, 1)  # Mirror the frame
    (h, w) = frame.shape[:2]

    # Preprocess frame
    blob = cv2.dnn.blobFromImage(frame, scalefactor=1/127.5, size=(300, 300), mean=127.5, swapRB=True)
    net.setInput(blob)
    predictions = net.forward()

    # Process predictions
    for i in range(predictions.shape[2]):
        confidence = predictions[0, 0, i, 2]
        if confidence > args["confidence"]:
            idx = int(predictions[0, 0, i, 1])
            box = predictions[0, 0, i, 3:7] * np.array([w, h, w, h])
            (startX, startY, endX, endY) = box.astype("int")

            # Draw bounding box and label
            label = "{}: {:.2f}%".format(CLASSES[idx], confidence * 100)
            cv2.rectangle(frame, (startX, startY), (endX, endY), COLORS[idx], 2)
            y = startY - 15 if startY - 15 > 15 else startY + 15
            cv2.putText(frame, label, (startX, y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLORS[idx], 2)

    # Show the mirrored output frame in full screen
    cv2.imshow("Frame", frame)

    # Break loop if 'q' is pressed
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q") or key == ord("Q"):
        break

    fps.update()

# Stop timer and display FPS info
fps.stop()
print("[INFO] Elapsed Time: {:.2f}".format(fps.elapsed()))
print("[INFO] Approximate FPS: {:.2f}".format(fps.fps()))

# Cleanup
cv2.destroyAllWindows()
vs.stop()



