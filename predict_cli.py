import torch
from torchvision import models, transforms
from PIL import Image
import json
import os

# -----------------------------
# Load Model
# -----------------------------
def load_model():
    model = models.resnet50(weights=None)
    model.fc = torch.nn.Linear(2048, 2)
    model.load_state_dict(torch.load("resnet50_insect.pth", map_location="cpu"))
    model.eval()
    return model

# -----------------------------
# Load Class Mapping
# -----------------------------
def load_mapping():
    with open("idx_to_class.json", "r") as f:
        return json.load(f)

# -----------------------------
# Image Preprocessing
# -----------------------------
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

# -----------------------------
# Prediction Function
# -----------------------------
def predict(image_path, model, idx_to_class):
    image = Image.open(image_path).convert("RGB")
    inp = transform(image).unsqueeze(0)

    with torch.no_grad():
        outputs = model(inp)
        pred_idx = torch.argmax(outputs, 1).item()

    return idx_to_class[str(pred_idx)]

# -----------------------------
# CLI Interaction
# -----------------------------
if __name__ == "__main__":
    print("\n🔍 Insect Harm Analysis — Farming AI Tool")
    print("=========================================\n")
    
    model = load_model()
    idx_to_class = load_mapping()

    while True:
        image_path = input("📂 Enter image file path (or type exit): ")

        if image_path.lower() == "exit":
            print("\n✓ Exiting... Goodbye!\n")
            break

        if not os.path.exists(image_path):
            print("❌ File not found. Try again.\n")
            continue

        try:
            result = predict(image_path, model, idx_to_class)
            print(f"🟢 Result: The insect is **{result.upper()}**\n")
        except Exception as e:
            print(f"⚠️ Error processing image: {e}\n")
