import os
import cv2
import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.callbacks import TensorBoard
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.utils import to_categorical

# Direcciones de las imágenes
test_dir = r'C:/Users/pablo/OneDrive/Escritorio/primer proye/fruit-classification10-class/versions/1/MY_data/test'
train_dir = r'C:/Users/pablo/OneDrive/Escritorio/primer proye/fruit-classification10-class/versions/1/MY_data/train'

# Listas de archivos en las carpetas
listaTest = os.listdir(test_dir)
listaTrain = os.listdir(train_dir)

# Parámetros de la imagen
ancho, alto = 200, 200

# Listas para entrenar y probar
etiquetas = []
fotos = []
datos_train = []
con = 0

# Procesamiento de imágenes de entrenamiento
for nameDir in listaTrain:
    print(f"Cargando imágenes de la clase: {nameDir}")
    nombre = os.path.join(train_dir, nameDir)
    
    for fileName in os.listdir(nombre):
        img_path = os.path.join(nombre, fileName)
        img = cv2.imread(img_path)  # Cambié aquí para leer la imagen en color (RGB)
        
        # Verifica si la imagen fue cargada correctamente
        if img is not None:
            img = cv2.resize(img, (ancho, alto), interpolation=cv2.INTER_CUBIC)
            img = img.reshape(ancho, alto, 3)  # Cambié aquí para que tenga 3 canales
            datos_train.append([img, con])
            fotos.append(img)
            etiquetas.append(con)
        else:
            print(f"Error al cargar la imagen: {img_path}")
    con += 1

# Listas para validación
etiquetas2 = []
fotos2 = []
datos_test = []
con2 = 0

# Procesamiento de imágenes de prueba
for nameDir2 in listaTest:
    nombre2 = os.path.join(test_dir, nameDir2)
    
    for fileName2 in os.listdir(nombre2):
        img_path2 = os.path.join(nombre2, fileName2)
        img2 = cv2.imread(img_path2)  # Cambié aquí para leer la imagen en color (RGB)
        
        # Verifica si la imagen fue cargada correctamente
        if img2 is not None:
            img2 = cv2.resize(img2, (ancho, alto), interpolation=cv2.INTER_CUBIC)
            img2 = img2.reshape(ancho, alto, 3)  # Cambié aquí para que tenga 3 canales
            datos_test.append([img2, con2])
            fotos2.append(img2)
            etiquetas2.append(con2)
        else:
            print(f"Error al cargar la imagen: {img_path2}")
    con2 += 1

# Escalar las imágenes
fotos = np.array(fotos).astype(float) / 255
print("Dimensiones de fotos de entrenamiento:", fotos.shape)
fotos2 = np.array(fotos2).astype(float) / 255
print("Dimensiones de fotos de prueba:", fotos2.shape)
etiquetas = to_categorical(etiquetas, num_classes=10)
etiquetas2 = to_categorical(etiquetas2, num_classes=10)

# Configuración del generador de imágenes
imgTrainGen = ImageDataGenerator(
    rotation_range=50,
    width_shift_range=0.3,
    height_shift_range=0.3,
    shear_range=15,
    zoom_range=[0.5, 1.5],
    vertical_flip=True,
    horizontal_flip=True
)

# Ajustar el generador al conjunto de imágenes
imgTrainGen.fit(fotos)

# Mostrar ejemplos de imágenes generadas
plt.figure(figsize=(20, 8))
for imagen, etiqueta in imgTrainGen.flow(fotos, etiquetas, batch_size=10, shuffle=False):
    for i in range(10):
        plt.subplot(2, 5, i + 1)
        plt.xticks([]) 
        plt.yticks([]) 
        plt.imshow(imagen[i])
        plt.title(f"Etiqueta: {etiqueta[i]}")
    plt.show()
    break

# Crear flujo de datos para entrenamiento
imgTrain = imgTrainGen.flow(fotos, etiquetas, batch_size=32)

# Modelo CNN
ModeloCNN = tf.keras.models.Sequential([
    tf.keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(200, 200, 3)),
    tf.keras.layers.MaxPooling2D(2, 2),
    tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2, 2),
    tf.keras.layers.Conv2D(128, (3, 3), activation='relu'),
    tf.keras.layers.MaxPooling2D(2, 2),
    
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(256, activation='relu'),
    tf.keras.layers.Dense(10, activation='softmax')  # 10 clases de frutas
])

# Compilar el modelo
ModeloCNN.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Usar TensorBoard para el monitoreo
BoardCNN = TensorBoard(log_dir=r"C:\Users\pablo\OneDrive\Escritorio\primer proye\Modelos\Modelo_CNN")

# Entrenamiento del modelo
ModeloCNN.fit(imgTrain, batch_size=32, validation_data=(fotos2, etiquetas2), epochs=100, callbacks=[BoardCNN],
              steps_per_epoch=int(np.ceil(len(fotos) / float(32))),
              validation_steps=int(np.ceil(len(fotos2) / float(32))))

# Guardar el modelo y pesos
ModeloCNN.save('ClasificadorCNN.h5')
ModeloCNN.save('pesosCNN.h5')

print('Listo el modelo CNN')
