# 🍎🍊 Clasificador de Frutas con Deep Learning (CNN)

Este proyecto implementa una Red Neuronal Convolucional (CNN) desarrollada en Python para clasificar distintos tipos de frutas a partir de imágenes. 

## 🚀 Descripción del Proyecto
El objetivo principal fue construir un modelo capaz de extraer características visuales de un dataset de imágenes y predecir con alta precisión el tipo de fruta. El modelo final fue entrenado, evaluado y exportado exitosamente (`ClasificadorCNN.h5`) para futuras inferencias.

## 🛠️ Tecnologías Utilizadas
- **Python** 
- **TensorFlow / Keras:** Construcción y entrenamiento de la arquitectura CNN.
- **OpenCV:** Preprocesamiento y carga de imágenes.
- **Jupyter Notebook / Anaconda:** Entorno de desarrollo y experimentación.


## ⚙️ Uso y Ejecución
Para cargar el modelo pre-entrenado y realizar predicciones:

1. Clona este repositorio.
2. Instala las dependencias: `pip install tensorflow opencv-python numpy`
3. Ejecuta el script principal:
   ```python
   # Ejemplo rápido de carga
   from tensorflow.keras.models import load_model
   modelo = load_model('ClasificadorCNN.h5')
