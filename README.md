🎯 **Object Detection & Gender Prediction System**

This project is a real-time object detection and classification system built using deep learning. It uses the YOLOv4 model to recognize and label objects in uploaded images 
through an interactive web application made with Streamlit. The system can also be expanded to predict gender or perform other classification tasks in the future.

📌 **Project Overview**

The main goal of this project is to make object detection accessible and user-friendly.
what it does:

• Loads YOLOv4 configuration and weight files directly from GitHub.

• Uses OpenCV's DNN module to detect and classify objects in images.

• Offers an interactive Streamlit web interface for uploading images and viewing detection results.

• Displays bounding boxes around detected objects with labels and confidence scores

• Includes sidebar sections for contact details and project information.

📂 **Dataset and Model**

• Object Classes: Loaded from a text file that lists all detectable items.

• Model Files: YOLOv4 configuration and weights are automatically downloaded from the official Darknet repository.

• Detection Logic: Uses OpenCV’s cv2.dnn_DetectionModel for image inference.

🛠️ **Technologies Used**

• Python 3.x – core programming language

• Streamlit – for the web interface

• OpenCV – for image processing and object detection

• NumPy – for handling arrays and image data

• Requests – to dynamically fetch model files

• HTML/CSS – to enhance the look and feel of the Streamlit app

🧭 **How It Works**

• The user uploads an image through the Streamlit interface.

• The app loads the YOLOv4 model (downloading files if they are not already stored locally).

• The image is processed and analyzed using OpenCV’s detection model.

• Detected objects are highlighted with colored bounding boxes and labeled with names and confidence percentages.

• The results are displayed alongside the original image for comparison.

📊 **Visualization & Data Handling**

• Detected objects are shown with bounding boxes and class labels.

• Confidence scores are displayed next to each label.

• Side-by-side layout for original and processed images.

🧩 **Key Functionalities**

• detect(path): Runs YOLOv4 detection on the uploaded image.

• cv2.rectangle(): Draws bounding boxes on detected objects.

• cv2.putText(): Adds object names and confidence scores.

• Dynamic model loading with error handling ensures files are downloaded only when needed.

🔐 **Security and Robustness**

• Includes error handling for failed downloads or missing files.

• Modular code allows future integration of new features, such as gender prediction or video input.

• Ensures resource-efficient operation by only loading necessary components.

📈  **Future Improvements**

• Add gender prediction using a separate CNN model.

• Support object detection in video streams (e.g., webcam input).

• Implement real-time object tracking for moving objects.

• Deploy as a full-stack application with Flask or FastAPI.

**Screenshot**: link: https://github.com/ArchiSaini18/Object-Detection-Gender-Prediction-System/blob/main/Screenshot%202025-11-18%20133758.png


