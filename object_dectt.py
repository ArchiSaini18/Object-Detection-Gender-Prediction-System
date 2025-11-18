import streamlit as st
import cv2
import numpy as ny
import requests
import os

file=open('objects_list.txt')
li=file.read().split("\n")
classes=list(map(str.strip,li))
file.close()


# URLs for cfg anf weights
cfg_url="https://raw.githubusercontent.com/AlexeyAB/darknet/master/cfg/yolov4.cfg"
weights_url="https://github.com/AlexeyAB/darknet/releases/download/darknet_yolo_v3_optimal/yolov4.weights"

if os.path.exists('yolov4.cfg') and os.path.exists('yolov4.weights'):
    pass
else:
    resp=requests.get(cfg_url)
    file=open('yolov4.cfg','wb') 
    file.write(resp.content)
    file.close()

    resp=requests.get(weights_url)
    file=open('yolov4.weights','wb')   
    file.write(resp.content)
    file.close() 

try:
    model=cv2.dnn_DetectionModel('yolov4.cfg','yolov4.weights')
    model.setInputSize(416,416)
    model.setInputScale(1/255)
except Exception as e:
    st.error(f"Error loading model: {e}")    

def detect(path):
    file_bytes=ny.asarray(bytearray(path.read()),dtype=ny.uint8)
    img=cv2.imdecode(file_bytes,cv2.IMREAD_COLOR)
    class_indx,class_prob,bboxes=model.detect(img,confThreshold=.75,nmsThreshold=.5)
  
    for box,cls,prob in zip(bboxes,class_indx,class_prob):
        x,y,w,h=box
        cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,255),2)
        cv2.putText(img,f'{classes[cls]} ({prob:2f})',(x,y-5),cv2.FONT_HERSHEY_PLAIN,1.5,(0,0,0),2)
    return img

st.markdown(
    """
    <style>
    /* Remove default padding and set full width */
    .block-container {
        max-width: 100% !important;
        padding-left: 0rem;
        padding-right: 0rem;
        padding-top: 0rem;
        padding-bottom: 0rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Example content
st.markdown('<div style="background:#4CAF50;color:white;padding:35px;font-size:45px;text-align:center;"><h1>Object Detection,& Gender Prediction</h1></div>', unsafe_allow_html=True)


st.sidebar.image("flag.png")
st.sidebar.header("Contact Us")
st.sidebar.text("9999999999")

st.sidebar.header("About Us")
st.sidebar.text("We are a group of AI Engineers working on CNNs")


upload_file=st.file_uploader("Choose a file",type=["png","jpg","jfif"])

st.markdown("""
<div style="
    display:flex;
    justify-content:space-between;
    width:77%;
    color:blue;
    padding:35px;
    font-size:39px;
">
    <div><h3>Object Classification</h3></div>
    <div><h3>Object Detection</h3></div>
</div>
""", unsafe_allow_html=True)

coln1,coln2=st.columns(2)
with coln1:
    if upload_file:
        st.image(upload_file,channels='BGR',width=350)
        btn=st.button('Prediction')

        with coln2:
            if btn:
                img=detect(upload_file)
                st.image(img,channels='BGR',width=350)
                
coln1, coln2 = st.columns(2)



