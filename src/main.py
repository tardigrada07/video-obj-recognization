import os

# Must be set before importing ultralytics
os.environ["YOLO_OFFLINE"] = "true"

from collections import defaultdict, deque
from math import dist

import cv2
import pygame
from ultralytics import YOLO, settings

SOURCE = 0  # 0 = webcam, or "video.mp4", or "rtsp://..."
MIN_MOVE = 15  # displacement in pixels that counts as movement

settings.update({"sync": False})  # disable analytics and crash reporting
model = YOLO("yolo26n.pt")  # must exist locally, no download in offline mode

# Recent center points of each tracked object, keyed by track ID
history = defaultdict(lambda: deque(maxlen=15))

cap = cv2.VideoCapture(SOURCE)
if not cap.isOpened():  # fail loudly if the source is unavailable
    raise SystemExit(f"Cannot open video source: {SOURCE}")

pygame.init()
screen = None
running = True

while running:
    ok, frame = cap.read()
    if not ok:  # end of stream or camera error
        print("No frame received, stopping.")
        break

    # Classes: person, bicycle, car, motorcycle, bus, truck
    r = model.track(frame, persist=True, classes=[0, 1, 2, 3, 5, 7], verbose=False)[0]

    if r.boxes.id is not None:  # None when nothing is being tracked
        for box, tid, cls in zip(r.boxes.xyxy, r.boxes.id, r.boxes.cls):
            x1, y1, x2, y2 = map(int, box)
            pts = history[int(tid)]
            pts.append(((x1 + x2) / 2, (y1 + y2) / 2))

            # Draw only objects that moved far enough within the history window
            if dist(pts[0], pts[-1]) > MIN_MOVE:
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(
                    frame,
                    f"{model.names[int(cls)]} #{int(tid)}",
                    (x1, y1 - 8),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2,
                )

    h, w = frame.shape[:2]
    if screen is None:  # create a frameless window matching the frame size
        screen = pygame.display.set_mode((w, h), pygame.NOFRAME)

    # OpenCV uses BGR channel order
    screen.blit(pygame.image.frombuffer(frame.tobytes(), (w, h), "BGR"), (0, 0))
    pygame.display.flip()

    for event in pygame.event.get():  # quit on q or Esc
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key in (pygame.K_q, pygame.K_ESCAPE)
        ):
            running = False

cap.release()
pygame.quit()
