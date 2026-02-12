import cv2
import os

def _get_model_path():
    """Resolve YOLO model path from env or known project locations."""
    candidates = [
        os.getenv("YOLO_MODEL_PATH"),
        "models/yolo/best.pt",
        "models/yolo/best.onnx",
        "models/Yolo_Module/best.pt",
    ]
    for path in candidates:
        if path and os.path.exists(path):
            return path
    return None


def detect_vehicle_number(image_path):
    """Detect vehicle number from image"""
    try:
        model_path = _get_model_path()
        if not model_path:
            print("Model not found. Checked YOLO_MODEL_PATH, models/yolo/best.pt, models/yolo/best.onnx")
            return None
        
        from ultralytics import YOLO
        
        model = YOLO(model_path)
        results = model.predict(image_path, conf=0.5)
        
        if not results or len(results) == 0:
            return None
        
        # Get detections
        boxes = results[0].boxes
        if len(boxes) == 0:
            return None
        
        # Get first detection
        x1, y1, x2, y2 = boxes[0].xyxy[0]
        x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
        
        # Read image and crop plate region
        img = cv2.imread(image_path)
        if img is None:
            return None
        plate_region = img[y1:y2, x1:x2]
        if plate_region.size == 0:
            return None
        
        # OCR with pytesseract
        try:
            import pytesseract
            text = pytesseract.image_to_string(plate_region, config='--psm 8').strip().upper()
            
            # Clean text (remove special chars, keep alphanumeric)
            text = ''.join(c for c in text if c.isalnum())
            
            if text and len(text) > 3:
                return text
        except Exception as e:
            print(f"OCR error: {e}")
            return None
        
        return None
        
    except Exception as e:
        print(f"Detection error: {e}")
        return None
