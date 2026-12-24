from tkinter import Tk, filedialog

import cv2
import numpy as np
import torch
from PIL import Image
from transformers import AutoImageProcessor, AutoModelForObjectDetection

# เลือกไฟล์รูป
root = Tk()
root.withdraw()
root.attributes("-topmost", True)
path = filedialog.askopenfilename(
    title="เลือกรูป",
    filetypes=[("รูปภาพ", "*.jpg *.jpeg *.jfif *.png *.webp"), ("ทุกไฟล์", "*.*")],
)
root.destroy()

if not path:
    raise SystemExit("ยังไม่ได้เลือกรูป")

# โหลดโมเดล
processor = AutoImageProcessor.from_pretrained("valentinafeve/yolos-fashionpedia")
model = AutoModelForObjectDetection.from_pretrained("valentinafeve/yolos-fashionpedia")

# อ่านรูป และแปลงเป็นรูปแบบของ OpenCV (BGR)
image = Image.open(path).convert("RGB")
frame = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

# ตรวจจับ
inputs = processor(images=image, return_tensors="pt")
with torch.no_grad():
    outputs = model(**inputs)

results = processor.post_process_object_detection(
    outputs, threshold=0.7, target_sizes=[(image.height, image.width)]
)[0]

# วาดกรอบและพิมพ์ผล
print("พบทั้งหมด", len(results["scores"]), "รายการ")
for box, score, label in zip(results["boxes"], results["scores"], results["labels"]):
    x1, y1, x2, y2 = box.int().tolist()
    text = f"{model.config.id2label[label.item()]}: {score.item():.2f}"
    print(text)
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.putText(frame, text, (x1, max(y1 - 10, 15)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

# บันทึกและแสดงผล
cv2.imwrite("result.jpg", frame)
cv2.namedWindow("YOLOS Object Detection", cv2.WINDOW_NORMAL)
cv2.imshow("YOLOS Object Detection", frame)
cv2.waitKey(0)
cv2.destroyAllWindows()