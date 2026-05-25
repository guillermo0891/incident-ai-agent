SOLUTIONS = {
    "auth": "Revisar logs de autenticación, restablecer tokens, validar tiempo de sesión.",
    "db": "Comprobar conexiones, índices y bloqueos; revisar uso de recursos y reiniciar servicio si es necesario.",
    "network": "Verificar latencia, routes, firewall; capturar pcap y revisar métricas de red."
}

def suggest_solution(topic_name: str, top_terms=None) -> str:
    key = (topic_name or "").lower()
    if "db" in key or "base" in key:
        return SOLUTIONS["db"]
    if "auth" in key or "login" in key:
        return SOLUTIONS["auth"]
    if "net" in key or "latencia" in key or "network" in key:
        return SOLUTIONS["network"]
    return "Investigar: " + (", ".join(top_terms[:5]) if top_terms else "revisar logs y métricas relevantes")