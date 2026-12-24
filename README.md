# Chapter 6: การพัฒนาโปรแกรมฝั่งลูกข่าย

**ชื่อ-นามสกุล:** (singha kongkaew)
**รหัสนักศึกษา:** 68149520328

## โมเดล AI ที่ใช้

- MobileNet V2: [TensorFlow Hub](https://tfhub.dev/google/tfjs-model/imagenet/mobilenet_v2_100_224/classification/3/default/1)
- YOLOS Fashionpedia: [Hugging Face](https://huggingface.co/valentinafeve/yolos-fashionpedia)

## รายละเอียดการทำงาน

1. `cars.html` ดึงข้อมูลจาก `cars.json` มาสร้างการ์ดรถ
2. `mobilenet.html` เลือกรูปแล้วให้โมเดลทายว่าเป็นอะไร พร้อมค่าความมั่นใจ
3. `fashion.py` เลือกรูปแล้วตรวจจับเสื้อผ้า วาดกรอบและบันทึกเป็น `result.jpg`

## วิธีติดตั้งและรันโปรแกรม

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

แบบฝึกหัดที่ 1 และ 2

```powershell
python -m http.server 8000
```

- http://localhost:8000/cars.html
- http://localhost:8000/mobilenet.html

แบบฝึกหัดที่ 3

```powershell
python fashion.py
```

## ผลการทำงาน

### เว็บไซต์ขายรถยนต์
![เว็บไซต์ขายรถยนต์](CHAPTER6/1.png)

### จำแนกรูปภาพด้วย MobileNet
![ผลการจำแนกรูป](CHAPTER6/2.png)

### ตรวจจับเสื้อผ้าด้วย YOLOS
![ผลการตรวจจับ](CHAPTER6/3.png)
