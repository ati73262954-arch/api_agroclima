import os
from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):
    """Consulta a la API de Gemini para obtener una acción correctiva en campo."""

    clave_api = os.environ.get("GEMINI_API_KEY")

    if not clave_api:
        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."

    try:
        cliente_ia = genai.Client(api_key=clave_api)

        prompt = (
            f"Actúa como un ingeniero agrónomo especialista en exportación de arándanos en Lambayeque, Perú. "
            f"tienes 20 años de experiencia en el control de calidad de arándanos y has estado en empresas importantes de exportación de arándanos."
            f"asi que ten cuenta el lote, la temperatura y la humedad reportadas, así como el estado de alerta del sistema de monitoreo."
            f"Una cámara frigorífica reporta: Lote={lote}, Temperatura={temperatura}°C, "
            f"Humedad={humedad}%, Estado={estado_alerta}. "
            f"Redacta en máximo 2 oraciones cortas una recomendación técnica inmediata para el operario."
            f"Reglas estrictas de planta (NO las cuestiones): <4.0°C es CONGELAMIENTO; 4.0°C-6.0°C es ÓPTIMO; >6.0°C es DESCOMPOSICIÓN. Aceptando el estado reportado como válido, indica en 2 líneas qué acción tomar."
        )

        respuesta = cliente_ia.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return respuesta.text.strip()

    except Exception as error:
        return f"No se pudo conectar con el servicio de IA: {str(error)}"