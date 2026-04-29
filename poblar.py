import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Post

posts_data = [
    {
        "titulo": "Tendencias en Business Intelligence 2026",
        "subtitulo": "Cómo los datos están transformando las decisiones empresariales",
        "contenido": "<p>El Business Intelligence ha evolucionado significativamente en los últimos años. Las organizaciones que adoptan culturas basadas en datos logran ventajas competitivas sostenibles.</p><p>Herramientas como Power BI, Tableau y Looker Studio permiten democratizar el acceso a la información dentro de las empresas, facilitando la toma de decisiones en todos los niveles organizacionales.</p>",
    },
    {
        "titulo": "OKRs: Cómo medir lo que realmente importa",
        "subtitulo": "Guía práctica para implementar Objectives and Key Results",
        "contenido": "<p>Los OKRs son un marco de gestión que permite alinear los objetivos de una organización desde el nivel estratégico hasta el operativo. Fueron popularizados por Andy Grove en Intel y adoptados masivamente por Google.</p><p>La clave está en definir objetivos ambiciosos pero alcanzables, y medirlos con resultados concretos y verificables.</p>",
    },
    {
        "titulo": "Python para analistas de datos: por dónde empezar",
        "subtitulo": "Recursos y ruta de aprendizaje para profesionales sin experiencia en programación",
        "contenido": "<p>Python se ha convertido en el lenguaje más popular para el análisis de datos. Su sintaxis clara y la disponibilidad de librerías como Pandas, NumPy y Matplotlib lo hacen accesible para profesionales de distintas áreas.</p><p>La ruta recomendada es: fundamentos del lenguaje, manejo de datos con Pandas, visualización y finalmente machine learning con Scikit-learn.</p>",
    },
    {
        "titulo": "NPS: más allá del número",
        "subtitulo": "Cómo convertir el Net Promoter Score en acción real",
        "contenido": "<p>El Net Promoter Score es una métrica ampliamente utilizada para medir la lealtad del cliente. Sin embargo, muchas organizaciones cometen el error de obsesionarse con el número sin entender las causas detrás de él.</p><p>Un programa de NPS efectivo combina la métrica cuantitativa con análisis cualitativo, cierre del ciclo con clientes detractores y seguimiento longitudinal de tendencias.</p>",
    },
    {
        "titulo": "Automatización de reportes con Power BI",
        "subtitulo": "De la actualización manual al reporte en tiempo real",
        "contenido": "<p>Uno de los mayores dolores de los equipos de datos es la actualización manual de reportes. Power BI permite configurar actualizaciones automáticas conectadas a distintas fuentes de datos.</p><p>Con el uso de Power Query, DAX y gateways de datos, es posible construir ecosistemas de reportería que se mantienen actualizados sin intervención humana.</p>",
    },
    {
        "titulo": "Churn prediction: anticipar antes de perder",
        "subtitulo": "Modelos de machine learning aplicados a la retención de clientes",
        "contenido": "<p>La predicción de churn permite identificar clientes en riesgo de abandono antes de que tomen la decisión de irse. Esto da tiempo a los equipos comerciales para actuar de forma proactiva.</p><p>Los modelos más utilizados para este problema son regresión logística, random forest y gradient boosting. La clave está en la calidad de las variables de comportamiento que se incluyen en el modelo.</p>",
    },
]

# Obtener usuarios existentes excluyendo superusuarios
usuarios = list(User.objects.filter(is_superuser=False))

if len(usuarios) < 6:
    print("⚠️ No hay suficientes usuarios no-superusuario. Se usarán los disponibles.")

if not usuarios:
    print("❌ No hay usuarios disponibles. Crea usuarios primero.")
else:
    for i, data in enumerate(posts_data):
        usuario = usuarios[i % len(usuarios)]
        post = Post.objects.create(
            titulo=data["titulo"],
            subtitulo=data["subtitulo"],
            contenido=data["contenido"],
            autor=usuario,
        )
        print(f"✅ Post creado: '{post.titulo}' — autor: {usuario.username}")

    print(f"\n✅ {len(posts_data)} posts creados exitosamente.")