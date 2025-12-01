# Insect-Harm-Analysis — Farming AI Tool
AI-Powered Insect Classification for Smart Farming

# Overview

The Insect Harm Analysis — Farming AI Tool uses a fine-tuned ResNet-50 deep learning model to classify insects into categories such as harmful or non-harmful.
This helps farmers and agricultural researchers quickly detect dangerous pests and prevent crop damage.

The tool runs fully offline and supports image-based predictions via a simple Python CLI.

🚀 Features

✔️ Deep Learning model (ResNet-50)
✔️ Classifies insects from images
✔️ Lightweight and easy to run
✔️ Works offline
✔️ CLI-based interaction
✔️ Useful for farms, research labs, and smart agriculture systems

# Model Architecture

Base Model: ResNet-50

Final FC Layer modified to output 2 classes

Trained on a custom insect dataset

Inputs resized to 224×224


# How It Works

Load the trained ResNet-50 model

Load the idx_to_class.json mapping

Preprocess the input image

Predict insect class (Harmful / Non-Harmful)

Display result in CLI

# Sample Prediction
<img width="884" height="208" alt="image" src="https://github.com/user-attachments/assets/f69a371e-a0ff-4245-880f-e670ff9438e9" />

# Uses / Applications
🌾 Agriculture & Farming

Early detection of harmful insects

Reduce crop loss

Support pest control decisions

🧪 Research & Labs

Classify insect samples

Analyze pest behavior

🤖 Smart Farming Systems

Integrate with drones or IoT devices

Build mobile apps for farmers

🛡️ Pest Control Services

Fast insect identification

Improved treatment selection

# Conclusion

The Insect Harm Analysis — Farming AI Tool delivers fast, accurate insect classification using deep learning. It supports real-world agricultural needs by enabling early pest detection and reducing reliance on expert identification.
With future improvements like multi-insect classification, mobile deployment, and drone integration, this project can evolve into a powerful system for smart and sustainable agriculture.
