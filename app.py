# Third-party libraries 
import PIL
import numpy as np
from PIL import Image
import streamlit as st

# Deep learning / ML libraries 
from tensorflow import keras

# Constants
MODEL_PATH = "Model/model.h5"
IMAGE_SIZE = 128
FRUIT_LABELS = {
    "Apple": 0,
    "Banana": 1,
    "Mango": 2,
    "Orange": 3,
    "Pineapple": 4,
}
LABEL_TO_FRUIT = {v: k for k, v in FRUIT_LABELS.items()}

def get_fruit_name(label_id):
    """Convert numeric label to fruit name."""
    return LABEL_TO_FRUIT.get(label_id, "Unknown")


def preprocess_image(img):
    """Resize and normalize image for model prediction."""
    resized = img.resize((IMAGE_SIZE, IMAGE_SIZE), PIL.Image.LANCZOS)
    img_array = np.array(resized, dtype="uint8") / 255.0
    return img_array


def classify_fruit(img_array, model):
    """Predict fruit type and confidence."""
    # Get predictions from the model 
    predictions = model.predict(img_array[np.newaxis, ...])
    # Extract confidence score as a percentage
    confidence = np.max(predictions[0]) * 100
    # Get the fruit type id with the highest prediction score
    fruit_id = int(np.argmax(predictions[0]))
    # Convert numeric fruit id to fruit name
    fruit_name = get_fruit_name(fruit_id)
    return fruit_name, confidence


# Streamlit HTML/CSS UI
st.markdown("""
    <div style="padding: 30px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; margin-bottom: 25px; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);">
        <center><h1 style="color: white; margin: 0; font-size: 48px; font-weight: bold;">🍎 Fruit Classifier 🍌</h1></center>
    </div>
    <div style="padding: 30px; background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); border-radius: 15px; margin-bottom: 25px;">
        <center><h3 style="color: #333;">Upload any Fruit Image for classification</h3>
        <h3 style="color: #667eea;">🍎 Apple • 🍌 Banana • 🍊 Orange • 🥭 Mango • 🍍 Pineapple</h3></center>
    </div>
""", unsafe_allow_html=True)

uploaded_image = None

# Image upload options
upload_option = st.selectbox(
    "How would you like to upload the image?",
    ("Please Select", "Upload image of fruit from device"),
)

# Handle image upload based on user selection
if upload_option == "Upload image of fruit from device":
    uploaded_file = st.file_uploader("Select an image", type=["jpg", "png", "jpeg"])
    if uploaded_file is not None:
        uploaded_image = Image.open(uploaded_file)
    
# If an image is uploaded, display and classify it
print(uploaded_image)
if uploaded_image is not None:
    try:
        st.image(uploaded_image, width=300, caption="Uploaded Image")
        if st.button("Classify"):
            img_array = preprocess_image(uploaded_image)
            model = keras.models.load_model(MODEL_PATH)
            fruit_name, confidence = classify_fruit(img_array, model)
            st.info(f'Classified as: **{fruit_name}** with confidence **{confidence:.2f}%**')
    except Exception as e:
        st.error("Please upload an image of appropriate format")
