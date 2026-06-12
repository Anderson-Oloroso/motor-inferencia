# ================================================================
# SISTEMA EXPERTO: Diagnóstico de PC
# Implementación con motor de inferencia hacia adelante
# ================================================================

# ──────────────────────────────────────────────────────────────
# COMPONENTE 1: BASE DE CONOCIMIENTO
# Aquí vive el conocimiento del experto técnico.
# Cada regla tiene: id, condiciones (lista de síntomas requeridos),
# conclusión y un factor de confianza de 0 a 1.
# ──────────────────────────────────────────────────────────────

base_de_conocimiento = [
    {
        "id": "R01",
        "descripcion": "Fuente de poder dañada",
        "condiciones": ["no_enciende", "sin_luces", "sin_sonido"],
        "conclusion": "Revisar o reemplazar la fuente de poder",
        "confianza": 0.92
    },
    {
        "id": "R02",
        "descripcion": "Falla de RAM",
        "condiciones": ["enciende", "pitidos_arranque", "sin_video"],
        "conclusion": "Probar con módulos de RAM de a uno",
        "confianza": 0.88
    },
    {
        "id": "R03",
        "descripcion": "Falla de tarjeta de video",
        "condiciones": ["enciende", "pantalla_negra", "sin_pitidos"],
        "conclusion": "Revisar tarjeta de video y conexiones del monitor",
        "confianza": 0.80
    },
    {
        "id": "R04",
        "descripcion": "Problemas de almacenamiento",
        "condiciones": ["enciende", "inicia_lento", "disco_al_100"],
        "conclusion": "Verificar salud del disco duro con herramienta SMART",
        "confianza": 0.85
    },
    {
        "id": "R05",
        "descripcion": "Infección por malware",
        "condiciones": ["enciende", "inicia_lento", "ventilador_siempre_activo"],
        "conclusion": "Escanear con antivirus y revisar procesos en segundo plano",
        "confianza": 0.72
    },
    {
        "id": "R06",
        "descripcion": "Driver o RAM dañada",
        "condiciones": ["enciende", "pantalla_azul_frecuente"],
        "conclusion": "Actualizar drivers y testear memoria RAM con MemTest86",
        "confianza": 0.87
    },
    {
        "id": "R07",
        "descripcion": "Sobrecalentamiento",
        "condiciones": ["enciende", "se_apaga_solo", "calor_excesivo"],
        "conclusion": "Limpiar ventiladores y reaplicar pasta térmica",
        "confianza": 0.90
    },{
        "id": "R08",
        "descripcion": "Código de error POST (Power-On Self-Test) por fallo de hardware",
        "condiciones": ["enciende_equipo", "tres_pitidos_seguidos", "pantalla_no_da_video"],
        "conclusion": "Fallo crítico en la inicialización o lectura de la memoria RAM (falta de refresco o error de paridad). Requiere limpieza de los slots o reasentamiento de los módulos físicos.",
        "confianza": 0.95
    },
    {
        "id": "R09",
        "descripcion": "Interrupción del hilo del controlador de video (Display Driver Timeout)",
        "condiciones": ["pantalla_congelada", "sin_motivo_aparente", "audio_sigue_sonando"],
        "conclusion": "Bloqueo o desbordamiento en el búfer del controlador de gráficos (GPU). El subsistema de video quedó sin respuesta. Se recomienda reiniciar el controlador mediante la combinación 'Win + Ctrl + Shift + B'.",
        "confianza": 0.88
    },
    {
        "id": "R10",
        "descripcion": "Desbordamiento del límite de tamaño de archivo en volumen de almacenamiento",
        "condiciones": ["pasar_archivo_a_usb", "dice_sin_espacio_suficiente", "archivo_es_mas_chico_que_capacidad", "archivo_pesa_mas_de_4gb"],
        "conclusion": "Limitación física del sistema de archivos FAT32 el cual no admite archivos individuales indexados superiores a 4 GB. Requiere migración del volumen a sistemas NTFS o exFAT.",
        "confianza": 0.99
    },
    {
        "id": "R11",
        "descripcion": "Inestabilidad por eventos de entrada capacitiva redundante (Toques Fantasma)",
        "condiciones": ["pantalla_tactil_activa", "interrupciones_entrada_masivas", "bloqueo_interfaz_usuario"],
        "conclusion": "Fallo en el digitalizador capacitivo debido a acumulación de estática suciedad o degradación del hardware del panel táctil. Requiere calibración del firmware o desactivación del dispositivo HID en el Administrador de Dispositivos.",
        "confianza": 0.90
    },
    {
        "id": "R12",
        "descripcion": "Cierre inesperado de aplicaciones por desbordamiento de memoria (App Crash)",
        "condiciones": ["ejecucion_software_activa", "cierre_abrupto_sin_error", "pico_consumo_ram"],
        "conclusion": "Excepción de violación de acceso de memoria o intervención del recolector de procesos del S.O. (Out-Of-Memory Killer) debido a fugas de memoria en la aplicación o falta de asignación en el archivo de paginación.",
        "confianza": 0.85
    },
]

# ──────────────────────────────────────────────────────────────
# COMPONENTE 2: BASE DE HECHOS (Working Memory)
# Estado actual del caso. Usamos un set de Python para
# representar los síntomas presentes (eficiente para búsqueda).
# ──────────────────────────────────────────────────────────────

base_de_hechos = set()   # vacía al inicio, se llena con los síntomas

# ──────────────────────────────────────────────────────────────
# COMPONENTE 3: MOTOR DE INFERENCIA
# Funciones de equiparación y resolución de conflictos
# ──────────────────────────────────────────────────────────────

def equiparar(base_conocimiento, hechos):
    """
    Proceso de equiparación (pattern matching).
    Retorna todas las reglas cuyas condiciones están satisfechas
    por los hechos actuales. Esto es el 'conflict set'.
    """
    conflict_set = []
    for regla in base_conocimiento:
        # Verificar si TODOS los síntomas de la regla están en los hechos
        # set.issubset() es O(len(condiciones)), más eficiente que un bucle
        if set(regla['condiciones']).issubset(hechos):
            conflict_set.append(regla)
    return conflict_set


def resolver_conflictos(conflict_set):
    """
    Estrategia de resolución de conflictos: mayor confianza.
    Si hay empate, preferir la regla con más condiciones (más específica).
    """
    if not conflict_set:
        return None
    return max(
        conflict_set,
        key=lambda r: (r['confianza'], len(r['condiciones']))
    )


def mostrar_ranking_completo(base_conocimiento, hechos):
    """
    Analiza la base de conocimiento y calcula el nivel de coincidencia parcial
    con los hechos reales recolectados, desplegando el ranking diferencial.
    """
    if not hechos:
        return

    ranking_potencial = []

    for regla in base_conocimiento:
        coincidentes = set(regla['condiciones']).intersection(hechos)
        total_regla = len(regla['condiciones'])
        
        # Si el usuario tiene al menos un síntoma de esta regla, entra al ranking
        if len(coincidentes) > 0:
            proximidad = len(coincidentes) / total_regla
            confianza_ponderada = regla['confianza'] * proximidad
            
            ranking_potencial.append({
                "regla": regla,
                "coincidentes": len(coincidentes),
                "total": total_regla,
                "score": confianza_ponderada
            })

    # Ordenar ranking de mayor a menor peso según score final
    ranking_potencial.sort(key=lambda x: x['score'], reverse=True)

    if not ranking_potencial:
        return

    print('\n  RANKING COMPLETO DE POSIBILIDADES (Diagnóstico Diferencial)')
    print('  ──────────────────────────────────────────────────────────────────────')
    print(f"  {'Estado / Peso':<16} | {'ID':<4} | {'Match':<6} | {'Confianza Relativa':<18} | {'Descripción'}")
    print('  ──────────────────────────────────────────────────────────────────────')
    
    for idx, item in enumerate(ranking_potencial, start=1):
        r = item['regla']
        pct_match = f"{item['score'] * 100:.0f}%"
        conteo = f"{item['coincidentes']}/{item['total']}"
        
        # Identificar si es el match perfecto aplicado arriba
        if item['coincidentes'] == item['total'] and idx == 1:
            estado = "★ Aplicado"
        else:
            estado = f"Posibilidad ({idx})"
            
        print(f"  {estado:<16} | {r['id']:<4} | {conteo:<6} | {pct_match:<18} | {r['descripcion']}")
    print('━' * 74)


def inferir(base_conocimiento, hechos):
    """
    Motor de inferencia principal.
    Ejecuta el ciclo de equiparación → resolución → ejecución.
    """
    print()
    print('━' * 74)
    print('  MOTOR DE INFERENCIA INICIADO')
    print('━' * 74)
    print(f'  Hechos recopilados en la sesión: {list(hechos)}')
    print()

    # Intento de equiparación perfecta
    conflict_set = equiparar(base_conocimiento, hechos)

    if not conflict_set:
        print('  ⚠ No se encontró un diagnóstico con el 100% de certeza del motor.')
        print('  Evaluando similitudes y aproximación de síntomas de respaldo...')
        mostrar_ranking_completo(base_conocimiento, hechos)
        return

    regla = resolver_conflictos(conflict_set)
# ──────────────────────────────────────────────────────────────
# COMPONENTE 4: INTERFAZ DE EXPLICACIÓN
# ──────────────────────────────────────────────────────────────

    print('  DIAGNÓSTICO PRINCIPAL')
    print('  ──────────────────────────────────────────────────────────────────────')
    print(f'  Regla aplicada: {regla["id"]} — {regla["descripcion"]}')
    print(f'  Recomendación:  {regla["conclusion"]}')
    print(f'  Confianza:      {regla["confianza"] * 100:.0f}%')
    print()

    print('  TRAZABILIDAD DEL RAZONAMIENTO')
    print('  ──────────────────────────────────────────────────────────────────────')
    print(f'  Síntomas clave detectados: {regla["condiciones"]}')
    
    # Mostrar el ranking completo calculado dinámicamente
    mostrar_ranking_completo(base_conocimiento, hechos)


# ──────────────────────────────────────────────────────────────
# COMPONENTE 5: INTERFAZ DE USUARIO DINÁMICA
# ──────────────────────────────────────────────────────────────

PREGUNTAS = {
    "no_enciende":              "¿El equipo NO enciende (sin luces, sin sonido)?",
    "sin_luces":                "¿No hay ninguna luz LED encendida?",
    "sin_sonido":               "¿No se escucha ningún sonido al encender?",
    "enciende":                 "¿El equipo SÍ enciende (hay luces y/o sonido)?",
    "pitidos_arranque":         "¿Se escuchan pitidos (beeps) al encender?",
    "sin_video":                "¿La pantalla no muestra absolutamente nada?",
    "pantalla_negra":           "¿La pantalla queda en negro (sin pitidos)?",
    "sin_pitidos":              "¿No se escuchan pitidos?",
    "inicia_lento":             "¿El equipo tarda más de 3 minutos en iniciar?",
    "disco_al_100":             "¿El administrador de tareas muestra disco al 100%?",
    "ventilador_siempre_activo":"¿El ventilador está siempre a máxima velocidad?",
    "pantalla_azul_frecuente":  "¿Aparece pantalla azul (BSOD) con frecuencia?",
    "se_apaga_solo":            "¿El equipo se apaga solo sin advertencia?",
    "calor_excesivo":           "¿El chasis está muy caliente al tacto?",
    "enciende_equipo":          "¿El equipo logra encender pero se interrumpe el POST?",
    "tres_pitidos_seguidos":    "¿Se escuchan exactamente tres pitidos seguidos?",
    "pantalla_no_da_video":     "¿La pantalla no emite señal de video alguna?",
    "pantalla_congelada":       "¿La interfaz en pantalla se congela repentinamente?",
    "sin_motivo_aparente":      "¿El congelamiento ocurre de la nada (sin carga pesada)?",
    "audio_sigue_sonando":      "¿El audio de fondo (música/juegos) se sigue escuchando al congelarse?",
    "pasar_archivo_a_usb":      "¿Estás intentando transferir un archivo a una unidad USB?",
    "dice_sin_espacio_suficiente":"¿El sistema arroja un error de espacio insuficiente?",
    "archivo_es_mas_chico_que_capacidad": "¿La capacidad de la USB es mayor que el tamaño del archivo?",
    "archivo_pesa_mas_de_4gb":  "¿El archivo individual pesa más de 4 GB?",
    "pantalla_tactil_activa":    "¿El equipo cuenta con un panel de pantalla táctil activo?",
    "interrupciones_entrada_masivas": "¿Se registran toques fantasmas o clicks involuntarios?",
    "bloqueo_interfaz_usuario": "¿Estas entradas masivas bloquean temporalmente el uso del mouse/teclado?",
    "ejecucion_software_activa": "¿Te sucede mientras usas programas o juegos demandantes?",
    "cierre_abrupto_sin_error":  "¿La aplicación se cierra sola de golpe y sin dar códigos de error?",
    "pico_consumo_ram":          "¿Has notado que el consumo de memoria RAM se eleva al máximo antes del cierre?"
}


def consultar_guiado():
    print()
    print('=' * 74)
    print('  SISTEMA EXPERTO: Diagnóstico Dinámico Inteligente')
    print('  Responde s (sí) o n (no) para aislar la falla de hardware/software')
    print('=' * 74)
    print()

    sintomas_descartados = set()

    while True:
        # 1. Buscar reglas que aún tienen posibilidades de cumplirse
        reglas_viables = [
            r for r in base_de_conocimiento
            if not any(sintoma in sintomas_descartados for sintoma in r['condiciones'])
        ]

        if not reglas_viables:
            break 

        # 2. Priorizar ramas según nivel de confianza de la regla
        reglas_viables.sort(key=lambda r: (r['confianza'], len(r['condiciones'])), reverse=True)

        # 3. Extraer el siguiente síntoma atómico a preguntar
        siguiente_sintoma = None
        for regla in reglas_viables:
            for cond in regla['condiciones']:
                if cond not in base_de_hechos and cond not in sintomas_descartados:
                    siguiente_sintoma = cond
                    break
            if siguiente_sintoma:
                break

        if not siguiente_sintoma:
            break

        # 4. Captura de la respuesta
        pregunta = PREGUNTAS.get(siguiente_sintoma, f"¿Se presenta el síntoma: '{siguiente_sintoma}'?")
        resp = input(f'  {pregunta} [s/n]: ').strip().lower()

        if resp == 's':
            base_de_hechos.add(siguiente_sintoma)
        else:
            sintomas_descartados.add(siguiente_sintoma)

    # Invocar el motor con el set consolidado
    inferir(base_de_conocimiento, base_de_hechos)


if __name__ == "__main__":
    consultar_guiado()