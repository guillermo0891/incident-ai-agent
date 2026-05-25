# gen_sample_tickets.py
import csv
import random
from datetime import datetime, timedelta
import os

random.seed(42)

OUT_DIR = "data"
OUT_FILE = os.path.join(OUT_DIR, "sample_tickets_large.csv")
N = 1000  # número de tiquetes a generar
START = datetime(2026, 4, 1)
END = datetime(2026, 5, 31, 23, 59, 59)

CATEGORIES = ["auth", "network", "db", "app", "infra", "security", "integration"]
PRIORITIES = ["baja", "media", "alta", "crítica"]
STATES = ["abierto", "en_progreso", "cerrado"]
AGENTS = ["soporte", "ops", "dbteam", "dev", "sec", "infra"]
SYSTEMS = ["Portal", "API-Gateway", "Postgres", "Notification-Service", "Mobile-App", "Auth-Service"]

TITLES = {
    "auth": ["Fallo login", "Token expirado", "Error 401 en inicio de sesión", "Restablecimiento contraseña fallido"],
    "network": ["Latencia alta", "Pérdida de paquetes", "Timeout en gateway", "Ruta inestable"],
    "db": ["Timeout consultas", "Deadlock en BD", "Conexiones max alcanzadas", "Índices faltantes"],
    "app": ["Notificación no entregada", "Crash en móvil", "Errores en UI", "Funcionalidad X fallando"],
    "infra": ["CPU alta en servidor", "OOM killer activado", "Disco lleno", "Reinicio inesperado"],
    "security": ["Alerta de intrusión", "Escaneo de vulnerabilidades", "Acceso no autorizado", "Certificado expirado"],
    "integration": ["Webhook fallido", "Sincronización perdida", "Cola saturada", "Error en API externa"]
}

DESCS = {
    "auth": "Usuario reporta que no puede iniciar sesión; aparece código de error 401. Revisar logs de auth.",
    "network": "Se observan picos de latencia en la región; tiempo de respuesta aumenta hasta 5s.",
    "db": "Consultas complejas tardan mucho y algunas fallan por timeout; revisar índices y conexiones.",
    "app": "Algunos usuarios no reciben notificaciones push; se reporta en Android e iOS.",
    "infra": "Servidor muestra 95% de CPU sostenida; múltiples procesos consumen memoria.",
    "security": "Se detectó intento de acceso desde IPs sospechosas; bloqueos automáticos activados.",
    "integration": "Sincronización con servicio externo falla intermitentemente con 502."
}

def random_datetime(start, end):
    delta = end - start
    sec = random.randrange(int(delta.total_seconds()))
    return start + timedelta(seconds=sec)

os.makedirs(OUT_DIR, exist_ok=True)

with open(OUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id","fecha","fecha_cierre","titulo","descripcion","categoria","prioridad","estado","agente","sistema_afectado"])
    for i in range(1, N+1):
        fecha = random_datetime(START, END)
        # probabilidad de cerrado depende del tiempo transcurrido
        if random.random() < 0.7:
            # resolución entre 1h y 7 días
            close_delta = timedelta(hours=random.randint(1, 24*7))
            fecha_cierre = fecha + close_delta
            if fecha_cierre > END + timedelta(days=7):
                fecha_cierre = ""
            else:
                fecha_cierre = fecha_cierre.isoformat()
        else:
            fecha_cierre = ""

        cat = random.choice(CATEGORIES)
        title = random.choice(TITLES[cat])
        desc = DESCS[cat]
        pr = random.choices(PRIORITIES, weights=[0.4,0.35,0.2,0.05])[0]
        state = random.choices(STATES, weights=[0.2,0.3,0.5])[0]
        agent = random.choice(AGENTS)
        system = random.choice(SYSTEMS)

        writer.writerow([
            i,
            fecha.isoformat(),
            fecha_cierre,
            title,
            desc,
            cat,
            pr,
            state,
            agent,
            system
        ])

print(f"Generated {N} tickets -> {OUT_FILE}")