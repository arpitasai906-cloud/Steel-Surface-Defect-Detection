# Steel Surface Defect Detection using Deep Learning

## Project Overview

This project focuses on automatically detecting and classifying steel surface defects using Deep Learning and Convolutional Neural Networks (CNN).

Traditional manual inspection of steel surfaces is time-consuming and prone to human error. This project provides an automated solution using AI to improve inspection efficiency and accuracy.

The system uses a CNN model trained on the NEU Surface Defect Database and provides predictions through a web application developed using Flask and React.js.

## Objectives

- Automate steel surface defect detection.
- Classify defects using CNN.
- Reduce manual inspection efforts.
- Improve quality inspection efficiency.
- Provide an easy-to-use web application.

## Dataset

The model uses the NEU Surface Defect Database.

The dataset is divided into:
- Training Dataset
- Validation Dataset


## Dataset Link
https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database


## Technologies Used

- Python
- TensorFlow
- Keras
- CNN (Convolutional Neural Network)
- Flask
- React.js
- HTML, CSS, JavaScript

## Model Architecture

The CNN model includes:

- Convolutional Layers
- Pooling Layers
- Dropout Layers
- Flatten Layer
- Dense Layers

Image preprocessing includes resizing, normalization, and data augmentation.

## Defect Categories

The system is designed to classify steel surface defects such as:

- Crazing
- Patches
- Scratches
- Rolled-in Scale

## Project Structure

```text
Steel-Surface-Defect-Detection/
│
├── backend/
│   ├── app.py
│   └── temp.jpg
│
├── frontend/
│
├── train/
├── validation/
│
├── train_model.py
│
├── app.doc
├── report.doc
├── train_model.doc
│
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/arpitasai906-cloud/Steel-Surface-Defect-Detection.git
```

### 2. Setup Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
```

Install the required Python packages.

### 3. Download the Trained Model

Download the trained model from the Google Drive link:

[Download Trained Model](YOUR-GOOGLE-DRIVE-LINK)

Place the downloaded `defect_model.h5` file inside the backend folder.

### 4. Run Backend

```bash
python app.py
```

Backend URL:

http://127.0.0.1:5000

### 5. Setup Frontend

Open another terminal:

```bash
cd frontend
npm install
npm start
```

Frontend URL:

http://localhost:3000


## Trained Model

[Download defect_model.h5](https://drive.google.com/file/d/13gIuoA-4UVBp0zWkFB86tu-bEWRSYltw/view?usp=sharing)



## How to Use

1. Open the web application.
2. Upload a steel surface image.
3. The Flask backend processes the image.
4. The CNN model predicts the defect category.
5. The prediction is displayed on the frontend.

## Conclusion

This project demonstrates how Deep Learning can be applied to industrial quality inspection.

By combining CNN, Flask, and React.js, the system provides an automated approach to steel surface defect classification.

Author

Arpita Sai

