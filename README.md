# 🔐 Protecting Images with Facial Biometrics

## 📌 Overview

Protecting Images with Facial Biometrics is a research-driven project that integrates facial recognition and image encryption to enhance data privacy and security. The system dynamically generates encryption keys from facial features extracted using Convolutional Neural Networks (CNNs), ensuring that sensitive images remain protected from unauthorized access and tampering.

---

## 🎯 Objectives

- Secure sensitive images using biometric-based encryption  
- Prevent unauthorized image access and model tampering  
- Eliminate dependence on static encryption keys  
- Enhance privacy in facial recognition systems  
- Combine deep learning and cryptography for real-world security  

---

## 🧠 Key Concepts Used

- Facial Biometrics  
- Convolutional Neural Networks (CNN)  
- Feature-based Hash Key Generation  
- AES (Advanced Encryption Standard)  
- Multi-layer Encryption  
- Image Encryption and Decryption  
- Privacy-Preserving Machine Learning  

---

## 🏗️ System Architecture

1. User Registration  
   - Facial images captured  
   - Facial features extracted using CNN  
   - Personalized hash key generated from features  

2. Verification  
   - Facial features re-extracted  
   - Identity verified before encryption/decryption  

3. Image Encryption  
   - Hash key derived from facial features  
   - Image encrypted using AES and XOR-based techniques  

4. Image Decryption  
   - User identity revalidated  
   - Correct facial features regenerate the hash key  
   - Encrypted image restored securely  

---

## 📂 Dataset

- Labeled Faces in the Wild (LFW) Dataset  
  - 13,000+ facial images  
  - Diverse identities  
  - 80:20 training-validation split  
  - Data augmentation (rotation, flipping, shifting, shearing)  

---

## 🧪 Model Details

- Model Type: Sequential CNN  
- Epochs: 50  
- Accuracy Achieved: **98.7%**  
- Framework: Keras  
- Face Detection: OpenCV Haar Cascades  

---

## 🔐 Encryption Strategy

- Facial features normalized before hashing  
- Secure hash generation using `hashlib`  
- Multi-layer XOR encryption  
- AES for final secure image transfer  
- Encryption keys never stored in plain text  

---

## 🛠️ Technologies Used

### Programming & Libraries
- Python  
- NumPy  
- OpenCV  
- Crypto Library  
- Hashlib  
- JSON  

### Machine Learning
- Keras  
- Convolutional Neural Networks  

### Security
- AES Encryption  
- Hash-based Key Generation  
- Feature-bound Encryption Keys  

---

## 📊 Results

- Achieved **98.7% facial recognition accuracy**  
- Successfully encrypted and decrypted images  
- Encrypted images unreadable without biometric verification  
- Resistant to brute-force and spoofing attacks  

---

## 🚀 Applications

- Secure image storage systems  
- Surveillance data protection  
- Healthcare image security  
- Law enforcement databases  
- Banking and identity verification  

---

## 🔮 Future Enhancements

- Real-time facial encryption  
- Mobile and IoT integration  
- Performance optimization  
- Smart security system deployment  

---

## 👤 Author

**Ritik Khare**  
MCA Graduate | AI & Security Enthusiast  
GitHub: https://github.com/khare01  

---

## 📄 Research Reference

This project is based on the research paper:

**“Protecting Images with Facial Biometrics: An Encryption Paradigm”**  
Ritik Khare, Jayasudha M  
School of Computer Science and Engineering, VIT Chennai
