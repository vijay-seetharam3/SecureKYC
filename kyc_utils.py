import pytesseract
import face_recognition

def extract_text(image_path):
    return pytesseract.image_to_string(image_path)

def match_faces(image1_path, image2_path):
    img1 = face_recognition.load_image_file(image1_path)
    img2 = face_recognition.load_image_file(image2_path)

    enc1 = face_recognition.face_encodings(img1)
    enc2 = face_recognition.face_encodings(img2)

    if enc1 and enc2:
        return face_recognition.compare_faces([enc1[0]], enc2[0])[0]
    return False