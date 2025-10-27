from ultralytics import YOLO
from utils import get_output_image, get_metrics
from pathlib import Path

def main():
    model = YOLO(r"models\valves_detector_model.pt")
    pid_path = Path(r"data\input\p&id_test1.jpg")

    results = model.predict(pid_path, imgsz=5024, conf=0.2)

    result = results[0]

    get_output_image(result, pid_path)
    
    get_metrics(result)

if __name__ == "__main__":
    main()