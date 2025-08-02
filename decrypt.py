import cv2
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import json
import hashlib
import time
import os
import numpy as np
from keras.models import load_model

model = load_model('improved_cnn_model.h5')

def hash_key(key):
    hashed_key = hashlib.sha256(key).digest()[:16]
    return hashed_key

def load_user_info(user_id):
    info_file = f"users/{user_id}_info.json"
    if os.path.exists(info_file):
        with open(info_file, "r") as f:
            return json.load(f)
    else:
        return None

def decrypt_image(encrypted_image_path, key, iv):
    with open(encrypted_image_path, 'rb') as f:
        encrypted_data = f.read()

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_data = unpad(cipher.decrypt(encrypted_data), AES.block_size)

    decrypted_image_path = encrypted_image_path.replace('_encrypted.enc', '_decrypted.jpg')
    with open(decrypted_image_path, 'wb') as f:
        f.write(decrypted_data)

    return decrypted_image_path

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

def face_detected(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
    return len(faces) > 0

def calculate_similarity(features1, features2):
    similarity = np.dot(features1, features2.T) / (np.linalg.norm(features1) * np.linalg.norm(features2))
    return similarity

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
            threshold = 0.99995  # Adjust as needed
            if similarity >= threshold:
                print("Identity verified.")
                encrypted_image_path = input("Enter the path of the encrypted image for decryption: ")
                if os.path.exists(encrypted_image_path):
                    print("Decrypting the image...")
                    details_path = encrypted_image_path.replace('_encrypted.enc', '_encrypted_details.json')
                    with open(details_path, 'r') as f:
                        encryption_details = json.load(f)
                    iv = bytes.fromhex(encryption_details["iv"])
                    decrypted_image_path = decrypt_image(encrypted_image_path, hash_key_value, iv)
                    print(f"Image decrypted and saved at: {decrypted_image_path}")
                else:
                    print("Error: The provided image path does not exist.")
            else:
                print("Identity verification failed.")
        else:
            print("Error: Failed to extract features from the live image.")
    else:
        print("User not found.")


if __name__ == "__main__":
    main()
