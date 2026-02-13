import random

def detect_disease(image_name):
    diseases = [
        {"disease":"Leaf Blight","treatment":"Use Copper Fungicide"},
        {"disease":"Powdery Mildew","treatment":"Spray Sulfur Solution"},
        {"disease":"Healthy Crop","treatment":"No Action Required"}
    ]

    return random.choice(diseases)
