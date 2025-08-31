import cv2
import torch
import yaml
from PIL import Image

# Model
model = torch.hub.load('ultralytics/yolov5', 'custom', path='best.pt')

# Set model parameters
model.conf = 0.45  # NMS confidence threshold
model.iou = 0.25  # NMS IoU threshold
model.agnostic = False  # NMS class-agnostic
model.multi_label = False  # NMS multiple labels per box
model.max_det = 1000  # maximum number of detections per image

# Load class names
with open("data.yaml", 'r') as stream:
    data = yaml.safe_load(stream)
    classes = data["names"]

cap = cv2.VideoCapture(0)

while (True):
    # Capture frame-by-frame
    ret, frame = cap.read()

    # Flip the frame horizontally
    frame = cv2.flip(frame, 1)

    # Inference
    results = model(frame)

    # Results
    df = results.pandas().xyxy[0]

    for i in range(len(df)):
        # get data from dataframe
        xmin = int(df.iloc[i]['xmin'])
        ymin = int(df.iloc[i]['ymin'])
        xmax = int(df.iloc[i]['xmax'])
        ymax = int(df.iloc[i]['ymax'])
        label = df.iloc[i]['name']

        # --- THIS IS THE NEW PART ---
        # Get the confidence score
        confidence = df.iloc[i]['confidence']
        # Create the text to display (label + confidence percentage)
        text_to_display = f"{label} {int(confidence * 100)}%"
        # --- END OF NEW PART ---

        # draw bounding box
        cv2.rectangle(frame, (xmin, ymin), (xmax, ymax), (255, 0, 0), 2)
        # Use the new text variable to display the label and score
        cv2.putText(frame, text_to_display, (xmin, ymin - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)

    # Display the resulting frame
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# When everything done, release the capture
cap.release()
cv2.destroyAllWindows()
