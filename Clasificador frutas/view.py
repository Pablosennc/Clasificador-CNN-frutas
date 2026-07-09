import tensorflow as tf
import cv2
import numpy as np
from keras.preprocessing.image import img_to_array

# Cargar el modelo entrenado
ModeloCNN = r"C:\Users\pablo\OneDrive\Escritorio\primer proye\ClasificadorCNN.h5"
CNN = tf.keras.models.load_model(ModeloCNN)

# Captura de video
cap = cv2.VideoCapture(0)

# Nombres de las frutas
nombres_frutas = ['manzana', 'default', 'kiwi', 'cherry', 'banana', 'mango', 'naranja', 'piña', 'frutilla', 'sandia']

while True:
    ret, frame = cap.read()

    # Redimensiona y normaliza la imagen
    frame_resized = cv2.resize(frame, (200, 200), interpolation=cv2.INTER_CUBIC)
    frame_normalized = np.array(frame_resized).astype(float) / 255
    
    # Asegura que la imagen tiene tres canales (RGB)
    img = img_to_array(frame_normalized)
    img = np.expand_dims(img, axis=0)
    
    # Realiza la predicción
    prediccion = CNN.predict(img)
    clase_predicha = np.argmax(prediccion)  # Encuentra el índice de la clase con mayor probabilidad
    
    # Muestra el nombre de la fruta predicha
    nombre_fruta = nombres_frutas[clase_predicha]
    
    # Escribe el nombre en la imagen
    cv2.putText(frame, f"Predicción: {nombre_fruta}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    # Muestra la imagen con la predicción
    cv2.imshow('Clasificador de Frutas', frame)
    
    # Agrega una condición de salida del bucle para cerrar la ventana
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Libera los recursos
cap.release()
cv2.destroyAllWindows()
