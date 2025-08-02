import cv2
import numpy as np
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import json
import hashlib
import time
import os
from keras.models import load_model
from Crypto.Random import get_random_bytes

# Load the pre-trained CNN model
model = load_model('improved_cnn_model.h5')

# Function to hash the key
def hash_key(key):
    hashed_key = hashlib.sha256(key).digest()[:16]
    return hashed_key

# Function to save user information (features and hash key) to a JSON file
def save_user_info(user_id, features):
    hash_key_value = hash_key(features.tostring())
    user_info = {"user_id": user_id, "features": features.tolist(), "hash_key": hash_key_value.hex()}
    with open(f"users/{user_id}_info.json", "w") as f:
        json.dump(user_info, f)

# Function to load user information (features and hash key) from a JSON file
def load_user_info(user_id):
    info_file = f"users/{user_id}_info.json"
    if os.path.exists(info_file):
        with open(info_file, "r") as f:
            return json.load(f)
    else:
        return None

# Function to extract features from an image using the pre-trained CNN model
def extract_features_from_image(image):
    if len(image.shape) == 3:
        grayscale_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        grayscale_image = image

    resized_image = cv2.resize(grayscale_image, (128, 128))
    normalized_input = resized_image / 255.0
    input_image = np.expand_dims(normalized_input, axis=0)
    features = model.predict(input_image)
    return features

# Function to capture a live image using the webcam
def capture_live_image():
    cap = cv2.VideoCapture(0)
    capture_time = 0
    max_capture_time = 3  # Maximum capture time in seconds

    # Open the camera for 5 seconds
    start_time = time.time()
    while time.time() - start_time < max_capture_time:
        ret, frame = cap.read()
        cv2.imshow("Face Scan", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Start face detection after the delay
    while True:
        ret, frame = cap.read()

        # Display the frame with rectangle if a face is detected
        cv2.imshow("Face Scan", frame)

        # Exit the loop if 'q' is pressed or a face is detected
        if cv2.waitKey(1) & 0xFF == ord('q') or face_detected(frame):
            break

    # Release the camera and close the window
    cap.release()
    cv2.destroyAllWindows()

    # Return the detected face
    return frame

# Function to check if a face is detected in the image
def face_detected(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
    return len(faces) > 0

# Function to save the user image to a file
def save_user_image(user_id, image):
    user_folder = f"users/{user_id}"
    if not os.path.exists(user_folder):
        os.makedirs(user_folder)
    image_path = f"{user_folder}/live_image.jpg"
    cv2.imwrite(image_path, image)
    return image_path

# Function to encrypt the user image using AES
def encrypt_image(image_path, hash_key):
    with open(image_path, "rb") as f:
        image_data = f.read()

    cipher = AES.new(hash_key, AES.MODE_CBC, iv=get_random_bytes(16))
    encrypted_data = cipher.encrypt(pad(image_data, AES.block_size))

    encrypted_image_path = image_path.replace('.jpg', '_encrypted.enc')
    with open(encrypted_image_path, 'wb') as f:
        f.write(encrypted_data)

    details = {
        "image_path": image_path,
        "encrypted_image_path": encrypted_image_path,
        "iv": cipher.iv.hex()
    }
    details_path = encrypted_image_path.replace('.enc', '_details.json')
    with open(details_path, 'w') as f:
        json.dump(details, f)

    return encrypted_image_path, details_path

# Function to calculate the similarity between two sets of features
def calculate_similarity(features1, features2):
    similarity = np.dot(features1, features2.T) / (np.linalg.norm(features1) * np.linalg.norm(features2))
    return similarity

# Main function
def main():
    user_id = input("Enter user ID: ")
    user_info = load_user_info(user_id)

    if user_info:
        print("User found. Verifying identity...")
        saved_features = np.array(user_info["features"])
        hash_key_value = bytes.fromhex(user_info["hash_key"])

        live_face = capture_live_image()
        live_features = extract_features_from_image(live_face)

        if live_features is not None:
            similarity = calculate_similarity(live_features, saved_features)
            print(similarity)
            threshold = 0.99995  # Adjust as needed 0.999995
            if similarity > threshold:
                print("Identity verified.")
                image_path = input("Enter image path to encrypt: ")
                encrypt_image(image_path, hash_key_value)
            else:
                print("Identity verification failed.")
        else:
            print("Error: Failed to extract features from the live image.")
    else:
        print("User not registered. Registering new user...")
        live_face = capture_live_image()
        live_features = extract_features_from_image(live_face)

        if live_features is not None:
            save_user_info(user_id, live_features)
            print("User registered.")
        else:
            print("Error: Failed to extract features from the live image.")

if __name__ == "__main__":
    main()
