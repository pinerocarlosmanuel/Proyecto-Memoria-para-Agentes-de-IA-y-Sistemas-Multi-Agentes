from pptx import Presentation
from pptx.util import Inches, Pt

# Crear presentación
prs = Presentation()

# Lista de títulos y contenidos
slides_content = [
    ("Introducción a la Inteligencia Artificial en el Marketing", ["Curso: IA Aplicada al Marketing Digital", "Nombre del docente / institución"]),
    ("Estructura del Curso: IA Aplicada al Marketing Digital", [
        "Conferencia 1: Introducción a la IA en el Marketing",
        "Conferencia 2: Ingeniería de Prompt",
        "Conferencia 3: Modelos de IA y herramientas útiles para el Marketing Digital",
        "Conferencia 4: Análisis Predictivo y Segmentación",
        "Conferencia 5: Personalización de la Experiencia del Cliente (CX)",
        "Conferencia 6: SEO y Marketing de Contenidos con IA",
        "Conferencia 7: Publicidad Digital Inteligente (PPC y Social Ads)",
        "Conferencia 8: Chatbots, Asistentes Virtuales y Marketing Conversacional",
        "Conferencia 9: Email Marketing y Automatización Inteligente",
        "Conferencia 10: Social Listening y Análisis de Sentimiento",
        "Conferencia 11: IA Generativa para Creatividades",
        "Conferencia 12: Pricing Dinámico y Optimización de Precios",
        "Conferencia 13: Ética, Privacidad y Futuro de la IA en Marketing",
        "Conferencia 14: Taller Práctico"
    ]),
    ("Objetivo de la Conferencia 1", [
        "Establecer las bases conceptuales sobre IA, ML y DL.",
        "Comprender su aplicación en el marketing digital.",
        "Identificar mitos y realidades sobre el uso de IA en este campo."
    ]),
    ("Agenda de la Conferencia 1", [
        "¿Qué es IA, ML y DL?",
        "Diferencias clave y aplicaciones en marketing.",
        "Impacto en el marketing digital actual.",
        "Mitos y realidades."
    ]),
    ("¿Qué es la Inteligencia Artificial (IA)?", ["Disciplina que busca que las máquinas imiten funciones humanas: aprender, razonar, resolver problemas."]),
    ("¿Qué es Machine Learning (ML)?", [
        "Subcampo de la IA.",
        "Algoritmos que aprenden automáticamente de los datos.",
        "Ejemplo: recomendaciones de productos."
    ]),
    ("¿Qué es Deep Learning (DL)?", [
        "Subcampo del ML.",
        "Usa redes neuronales profundas.",
        "Ejemplo: reconocimiento de imágenes y voz."
    ]),
    ("Comparación IA – ML – DL", ["IA: concepto general.", "ML: técnicas de aprendizaje.", "DL: algoritmos más avanzados."]),
    ("Aplicaciones de IA en Marketing Digital", ["Segmentación de audiencias.", "Automatización de campañas.", "Predicción de tendencias."]),
    ("Ejemplos prácticos en marketing digital", ["Chatbots y asistentes virtuales.", "Recomendadores de productos.", "Optimización de anuncios."]),
    ("Casos de uso destacados", ["Email marketing inteligente.", "Publicidad programática.", "Personalización web."]),
    ("Impacto actual de la IA en Marketing", ["Mayor personalización.", "Toma de decisiones basada en datos.", "Optimización de recursos y ROI."]),
    ("Beneficios principales", ["Ahorro de tiempo.", "Mayor precisión en segmentación.", "Experiencias personalizadas para el cliente."]),
    ("Retos y desafíos", ["Privacidad y ética.", "Dependencia tecnológica.", "Calidad de los datos."]),
    ("Mitos de la IA en marketing", [
        "La IA reemplazará totalmente a los humanos.",
        "La IA es 100% autónoma.",
        "Sólo las grandes empresas pueden usar IA."
    ]),
    ("Realidades", [
        "Complementa al trabajo humano.",
        "Requiere supervisión y estrategia.",
        "Herramientas accesibles también para pymes."
    ]),
    ("Resumen de ideas clave", [
        "Diferencias entre IA, ML y DL.",
        "Aplicaciones en marketing digital.",
        "Impacto, beneficios y retos.",
        "Mitos vs. realidades."
    ]),
    ("Conclusiones y preguntas", [
        "La IA es un habilitador del marketing digital.",
        "El éxito depende de la calidad de los datos y la estrategia.",
        "Espacio abierto para dudas y discusión."
    ])
]

# Crear diapositivas con título y contenido
for title, content in slides_content:
    slide_layout = prs.slide_layouts[1]  # Título y contenido
    slide = prs.slides.add_slide(slide_layout)
    title_placeholder = slide.shapes.title
    content_placeholder = slide.placeholders[1]
    title_placeholder.text = title
    content_placeholder.text = "\n".join(content)

# Guardar archivo
prs.save("Conferencia1_IA_Marketing.pptx")
