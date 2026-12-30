from pathlib import Path
import numpy as np
import onnxruntime as ort
from PIL import Image, ImageOps

HERE = Path(__file__).parent
SURE = 0.3
PERSON = 0

# the couch because my leopard blanket defeated the model, rawr :3
COUCH = (0.30, 0.55, 0.80, 1.00) # left, top, right, bottom (0 to 1)

model = ort.InferenceSession(str(HERE / "yolo26n.onnx"))

def look(path):
    img = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    w, h = img.size
    left, top, right, bottom = COUCH
    img = img.crop((int(left * w), int(top * h), int(right * w), int(bottom * h)))
    img = img.resize((640,640))
    x = np.asarray(img, dtype=np.float32) / 255
    x = x.transpose(2, 0, 1)[None]
    return model.run(None, {"images": x})[0][0]

def person_score(path):
    best = 0
    for x1, y1, x2, y2, score, cls in look(path):
        if cls == PERSON and score > best:
            best = score
    return best

def person_here(path):
    return person_score(path) > SURE

if __name__ == "__main__":
    for name in ("bed", "empty"):
        photo = HERE / "test" / f"{name}.jpg"
        print(f"{name}: {person_here(photo)} ({person_score(photo):.2f})")
    