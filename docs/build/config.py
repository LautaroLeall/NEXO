# Configuración editable de los PDF de NEXO.
# Cambiá estos valores y volvé a correr: python build_pdfs.py

VERSION = "2.2"
VERSIONS = {"01_BRANDING.md": "2.2", "05_VENTAS_CORTO.md": "2.2", "06_VENTAS_LARGO.md": "2.2", "10_MODULO_COSTOS.md": "1.0"}   # versión propia de cada documento (opcional)
DATE_TEXT = "28 de noviembre de 2026"

# Datos de contacto de los PDF de ventas.
# Los valores por defecto (Lautaro) figuran en los .md; se reemplazan por estos al generar.
DEFAULT_EMAIL = "lautaroleal4@gmail.com"
DEFAULT_WHATSAPP = "+54 9 381 339 9463"
EMAIL = "lautaroleal4@gmail.com"      # <- cambiar por el contacto comercial
WHATSAPP = "+54 9 381 339 9463"       # <- cambiar por el contacto comercial

# Documentos: archivo -> (titulo de portada, subtitulo, estilo, tabla de contenidos, audiencia)
DOCS = [
    ("01_BRANDING.md", "Manual de marca", "Logo, color, tipografía, componentes, voz y piezas de comunicación", "doc", True, "Uso interno y proveedores"),
    ("02_DOCUMENTACION_FUNCIONAL.md", "Documentación funcional", "Qué hace NEXO, reglas de dominio, roles y procesos", "doc", True, "Equipo, RR. HH., diseño"),
    ("03_DOCUMENTACION_TECNICA.md", "Documentación técnica", "Arquitectura, base de datos, seguridad y operación", "doc", True, "Desarrollo"),
    ("04_ADMIN_INTERNO.md", "Gestión interna", "Decisiones, plan, legal, riesgos y comercial", "doc", True, "Uso interno de los fundadores"),
    ("05_VENTAS_CORTO.md", "NEXO", "Todo tu equipo, en un solo lugar", "brochure", False, ""),
    ("06_VENTAS_LARGO.md", "Propuesta de valor y programa piloto", "Horarios, asistencia y solicitudes para equipos chicos", "doc", False, "Clientes"),
    ("07_BACKLOG_GENERAL.md", "Backlog de desarrollo", "Orden de trabajo, estimaciones y criterios del MVP", "doc", True, "Desarrollo"),
    ("08_BACKLOG_FRONTEND.md", "Backlog de frontend", "Historias FE-NNN · React + TypeScript", "doc", True, "Desarrollo"),
    ("09_BACKLOG_BACKEND.md", "Backlog de backend", "Historias BE-NNN · Supabase + PostgreSQL", "doc", True, "Desarrollo"),
    ("10_MODULO_COSTOS.md", "Módulo Costos", "Costo laboral estimado: reglas, motor, pantallas y datos", "doc", True, "Todo el equipo"),
]
