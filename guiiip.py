import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
import cv2
import pyttsx3
from ultralytics import YOLO
from tensorflow.keras.models import load_model

# Load models
detector = YOLO("yolov8n.pt")
classifier = load_model("my_model.h5")

engine = pyttsx3.init()

classes = {
1:'Speed limit (20km/h)',2:'Speed limit (30km/h)',3:'Speed limit (50km/h)',
4:'Speed limit (60km/h)',5:'Speed limit (70km/h)',6:'Speed limit (80km/h)',
7:'End of speed limit (80km/h)',8:'Speed limit (100km/h)',9:'Speed limit (120km/h)',
10:'No passing',11:'No passing veh > 3.5 tons',12:'Right-of-way at intersection',
13:'Priority road',14:'Yield',15:'Stop',16:'No vehicles',
17:'Veh > 3.5 tons prohibited',18:'No entry',19:'General caution',
20:'Dangerous curve left',21:'Dangerous curve right',22:'Double curve',
23:'Bumpy road',24:'Slippery road',25:'Road narrows on the right',
26:'Road work',27:'Traffic signals',28:'Pedestrians',
29:'Children crossing',30:'Bicycles crossing',31:'Beware of ice/snow',
32:'Wild animals crossing',33:'End speed + passing limits',
34:'Turn right ahead',35:'Turn left ahead',36:'Ahead only',
37:'Go straight or right',38:'Go straight or left',
39:'Keep right',40:'Keep left',41:'Roundabout mandatory',
42:'End of no passing',43:'End no passing veh > 3.5 tons'
}

file_path = ""

# GUI
top = tk.Tk()
top.title("Traffic Sign Detection System")
top.geometry("900x650")

result_label = tk.Label(top,font=("Arial",16,"bold"))
result_label.pack(pady=10)

confidence_label = tk.Label(top,font=("Arial",12))
confidence_label.pack()

image_label = tk.Label(top)
image_label.pack()

def upload_image():
    global file_path

    file_path = filedialog.askopenfilename()

    if file_path:

        img = Image.open(file_path)
        img.thumbnail((400,400))

        img_tk = ImageTk.PhotoImage(img)

        image_label.config(image=img_tk)
        image_label.image = img_tk

        detect_and_classify()

def detect_and_classify():

    global file_path

    img = cv2.imread(file_path)

    results = detector(img)

    sign_detected = False

    for r in results:

        boxes = r.boxes.xyxy

        for box in boxes:

            x1,y1,x2,y2 = map(int,box)

            crop = img[y1:y2,x1:x2]

            crop = cv2.resize(crop,(30,30))
            crop = crop/255.0
            crop = np.expand_dims(crop,axis=0)

            prediction = classifier.predict(crop)

            index = np.argmax(prediction)
            confidence = np.max(prediction)

            sign_detected = True

            if confidence < 0.6:
                result = "Unknown Traffic Sign"
            else:
                result = classes[index+1]

            result_label.config(text=result)
            confidence_label.config(text=f"Confidence: {confidence*100:.2f}%")

            engine.say(result)
            engine.runAndWait()

    if not sign_detected:

        result_label.config(text="No Traffic Sign Detected")
        confidence_label.config(text="")

upload_btn = tk.Button(top,text="Upload Image",
                       command=upload_image,
                       font=("Arial",14),
                       bg="blue",
                       fg="white")

upload_btn.pack(pady=20)

top.mainloop()