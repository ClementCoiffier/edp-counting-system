"""Prototype initial : comptage avec la solution ObjectCounter d'Ultralytics.

Essai ayant servi de base a la logique de comptage, remplacee ensuite par un
compteur maison (``edp_counter.counter.LineCounter``) plus simple a tester.
"""
import cv2
from ultralytics import YOLO
from ultralytics.solutions import object_counter

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture("3bikes.mp4")
assert cap.isOpened(), "Erreur de lecture de la video"

# Ligne de comptage verticale
region_points = [(400, 0), (400, 1080)]

counter = object_counter.ObjectCounter()
counter.set_args(view_img=True, reg_pts=region_points,
                 classes_names={1: "bicycle"}, draw_tracks=True)

while cap.isOpened():
    success, im0 = cap.read()
    if not success:
        break
    im0 = cv2.resize(im0, (640, 480))
    tracks = model.track(im0, persist=True, show=False, classes=1)
    im0 = counter.start_counting(im0, tracks)

cap.release()
cv2.destroyAllWindows()
