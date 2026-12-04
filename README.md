# ☁️ Sentiment Cloud
## Servicio Web de Análisis de Sentimientos (NLP)

### Datos generales

- **Universidad:** Universidad Tecnológica de Honduras (UTH)
- **Estudiante:** Linda Rosibel Medina Lanza
- **Asignatura:** Computación en la Nube
- **Docente:** Ing. Asalia Zavala
- **Fecha:** 03 de diciembre de 2026

## Descripción del servicio

Sentiment Cloud es una aplicación web desarrollada mediante técnicas de Machine Learning y Procesamiento de Lenguaje Natural (NLP), que permite analizar reseñas o comentarios en inglés y clasificarlos automáticamente en tres categorías: positivo, negativo y neutral.

La aplicación muestra el sentimiento identificado, el porcentaje de confianza estimada del modelo y las probabilidades correspondientes a cada categoría.

## Tecnologías utilizadas

- Kaggle
- Google Colab
- Python
- Scikit-Learn
- TF-IDF
- Logistic Regression
- Joblib
- GitHub
- Streamlit Community Cloud

## Base de datos

Para el entrenamiento del modelo se utilizó el conjunto de datos Amazon Fine Food Reviews, obtenido de Kaggle.

Se seleccionó una muestra balanceada de 15,000 reseñas, distribuidas de la siguiente manera:

| Sentimiento | Cantidad |
|---|---:|
| Positivo | 5,000 |
| Negativo | 5,000 |
| Neutral | 5,000 |
| Total | 15,000 |

## Entrenamiento del modelo

Se realizó la limpieza y preparación de los datos, eliminando valores nulos, textos duplicados, etiquetas HTML y caracteres especiales.

Posteriormente, se dividió la información en un 80% para entrenamiento y un 20% para pruebas.

Se utilizó un pipeline compuesto por TfidfVectorizer y LogisticRegression. Finalmente, el modelo fue exportado mediante Joblib para su implementación en Streamlit.

## Resultados de la evaluación

| Indicador | Resultado |
|---|---:|
| Total de registros | 15,000 |
| Datos de entrenamiento | 12,000 |
| Datos de prueba | 3,000 |
| Exactitud del modelo | 69.9% |

## Pruebas de funcionamiento en Streamlit

| Comentario | Sentimiento identificado | Confianza estimada |
|---|---|---:|
| Sad | Negativo | 65.26% |
| Happy | Positivo | 74.38% |
| Think | Neutral | 55.23% |

## Enlaces del proyecto

- [Base de datos en Kaggle](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews)
- [Notebook de entrenamiento en Google Colab](https://colab.research.google.com/drive/109U4nDJL-T2k92F9f6hR8bgDxPsNq6GG?usp=sharing)
- [Repositorio en GitHub](https://github.com/medinalinda483-art/analizador-sentimientos-Linda)
- [Aplicación publicada en Streamlit](https://nlp-sentimientos-linda.streamlit.app/)

## Evidencias del proyecto

### Evaluación del modelo en Google Colab

![Evaluación del modelo](metricas_colab.png)

### Matriz de confusión

![Matriz de confusión](matriz_confusion.png)

### Prueba de sentimiento positivo

![Sentimiento positivo](prueba_positiva.png)

### Prueba de sentimiento negativo

![Sentimiento negativo](prueba_negativa.png)

### Prueba de sentimiento neutral

![Sentimiento neutral](prueba_neutral.png)

## Conclusión

Mediante esta actividad se logró desarrollar y desplegar un servicio web de análisis de sentimientos utilizando herramientas de computación en la nube. Se realizó el proceso de obtención de datos, entrenamiento, evaluación, exportación del modelo y publicación de la aplicación.

Esta actividad permitió poner en práctica los conocimientos adquiridos en la asignatura y comprender cómo un modelo de Machine Learning puede integrarse en una aplicación web accesible desde Internet.
