import re
from pathlib import Path
import joblib
import streamlit as st

st.set_page_config(page_title='Sentiment Cloud', page_icon='☁️', layout='centered')

@st.cache_resource
def cargar_modelo():
    return joblib.load(Path(__file__).parent / 'modelo_sentimientos.joblib')

def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'<[^>]+>', ' ', texto)
    texto = re.sub(r'[^a-z\s]', ' ', texto)
    return re.sub(r'\s+', ' ', texto).strip()

st.title('☁️ Sentiment Cloud')
st.subheader('Servicio web de análisis de sentimientos (NLP)')
st.caption('Universidad Tecnológica de Honduras | Computación en la Nube')
a, b = st.columns(2)
a.metric('Exactitud en prueba', '69.9%')
b.metric('Reseñas utilizadas', '15,000')
st.divider()
modelo = cargar_modelo()
comentario = st.text_area('Ingrese una reseña o comentario en inglés', height=150, placeholder='Excellent product, I love it!')
if st.button('Analizar Sentimiento', type='primary', use_container_width=True):
    texto = limpiar_texto(comentario)
    if not texto:
        st.warning('Ingrese una reseña válida en inglés.')
    else:
        prediccion = modelo.predict([texto])[0]
        probabilidades = modelo.predict_proba([texto])[0]
        confianza = float(max(probabilidades))
        if prediccion == 'Positivo':
            st.success('😊 Sentimiento positivo')
        elif prediccion == 'Negativo':
            st.error('😞 Sentimiento negativo')
        else:
            st.info('😐 Sentimiento neutral')
        st.metric('Confianza estimada del modelo', f'{confianza * 100:.2f}%')
        st.progress(confianza)
        st.subheader('Probabilidades por categoría')
        for categoria, probabilidad in zip(modelo.classes_, probabilidades):
            st.write(f'{categoria}: {probabilidad * 100:.2f}%')
            st.progress(float(probabilidad))
st.divider()
st.caption('Modelo entrenado con reseñas en inglés de Amazon Fine Food Reviews.')
st.caption('Desarrollado por Linda Rosibel Medina Lanza | Ing. Asalia Zavala')
