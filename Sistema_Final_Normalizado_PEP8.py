
"""
=============================================================================
SISTEMA INTEGRADO DE MONITOREO INDUSTRIAL Y ENERGÉTICO (TAREA 4)
Módulos integrados: sensores MPU-6050, sensor SDM,
inversores solares y calderas.
Estándar de estilo: PEP 8
=============================================================================
"""

# ==========================================
# 1. DICCIONARIOS DE CONFIGURACIÓN DE SENSORES
# ==========================================

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }
}

sensor_sdm = {
    "0x0000": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x0002": {
        "phase": "L2",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x0004": {
        "phase": "L3",
        "data_format": "Float32",
        "alarm_threshold": 100
    }
}


# ==========================================
# 2. FUNCIONES DE MONITOREO Y OPTIMIZACIÓN
# ==========================================

def consultar_mpu() -> None:
    """Gestiona la consulta interactiva de los registros del MPU-6050."""
    print("\n=== CONSULTA DINÁMICA DE REGISTROS MPU-6050 ===")
    print("Direcciones disponibles de referencia: 0x3B, 0x3D, 0x6B")
    print("Escribe 'salir' para volver al menú principal.\n")

    intentos_maximos = 5
    contador_intentos = 0

    while contador_intentos < intentos_maximos:
        contador_intentos += 1
        print(
            f"--- Intento {contador_intentos} "
            f"de {intentos_maximos} ---"
        )

        busqueda = input(
            "Ingrese la dirección hexadecimal o nombre "
            "del registro MPU: "
        ).strip()

        if busqueda.lower() == 'salir':
            print("Saliendo al menú principal...")
            break

        clave_encontrada = None
        for k, v in registro_mpu.items():
            if (
                k.lower() == busqueda.lower()
                or v["register_name"].lower() == busqueda.lower()
            ):
                clave_encontrada = k
                break

        especificaciones = registro_mpu.get(clave_encontrada)

        if especificaciones:
            print(
                f"\n[ÉXITO] Registro encontrado para: "
                f"{clave_encontrada}"
            )
            print(
                f"  • Nombre del Registro: "
                f"{especificaciones.get('register_name')}"
            )
            print(
                f"  • Máscara de Bits:    "
                f"{hex(especificaciones.get('bit_mask'))}"
            )
            print(
                f"  • Tasa de Muestreo:   "
                f"{especificaciones.get('sampling_rate')} Hz\n"
            )
        else:
            print(
                "\n[AVISO] El registro ingresado no existe en el "
                "mapa de memoria o no es válido.\n"
            )


def consultar_sdm() -> None:
    """Gestiona el monitoreo de los registros eléctricos del sensor SDM."""
    print("\n=== CONSULTA DE REGISTROS SENSOR SDM ===")
    print("Direcciones disponibles: 0x0000, 0x0002, 0x0004")
    print("También puede buscar por fase: L1, L2, L3")
    print("Escribe 'salir' para volver al menú principal.\n")

    ciclos = 0
    conteo_ciclos = 10

    while ciclos < conteo_ciclos:
        entrada = input(
            "Introduzca dirección o fase del sensor SDM (o 'salir'): "
        ).strip()

        if entrada.lower() == "salir":
            print("Saliendo al menú principal.")
            break

        ciclos += 1
        datos = sensor_sdm.get(entrada)

        if datos is None:
            for clave, valor in sensor_sdm.items():
                if valor["phase"].lower() == entrada.lower():
                    datos = valor
                    entrada = clave
                    break

        if datos is not None:
            print(f"\n[ÉXITO] Dirección: {entrada}")
            for campo, valor in datos.items():
                print(f"  • {campo}: {valor}")
            print()
        else:
            print("\n[AVISO] Dirección o fase no encontrada.\n")


def validar_frecuencia_red(
    frecuencias_nodo: list[float]
) -> None:
    """Valida los umbrales operativos de frecuencia en los inversores solares."""
    print(
        "\n=== VALIDACIÓN DE FRECUENCIA DE RED "
        "(INVERSOR SOLAR) ==="
    )

    for frecuencia_actual in frecuencias_nodo:
        if frecuencia_actual < 59.5 or frecuencia_actual > 60.5:
            print(
                f"[ALERTA] DESFASE DETECTADO: "
                f"{frecuencia_actual} Hz fuera de rango."
            )

    print("[INFO] Validación de frecuencia completada.\n")


def filtrar_ruido_termico(
    temperaturas_caldera: list[float]
) -> list[float]:
    """Filtra el ruido térmico calculando el promedio móvil acumulado en O(N)."""
    print(
        "\n=== FILTRADO TÉRMICO DE CALDERAS "
        "(OPTIMIZADO O(N)) ==="
    )

    temperaturas_filtradas = []
    suma_temporal = 0.0

    for i, temperatura in enumerate(temperaturas_caldera):
        suma_temporal += temperatura
        promedio = suma_temporal / (i + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


# ==========================================
# 3. CONTROLADOR DE FLUJO PRINCIPAL (MENÚ)
# ==========================================

def menu_principal() -> None:
    """Controla el flujo de ejecución unificado del sistema."""
    while True:
        print("\n=================================================")
        print("     SISTEMA INTEGRADO DE MONITOREO INDUSTRIAL   ")
        print("=================================================")
        print("1. Consultar MPU-6050")
        print("2. Consultar Sensor SDM")
        print("3. Ejecutar Análisis de Frecuencia de Red (Solar)")
        print("4. Ejecutar Filtrado Térmico Optimizado (Calderas)")
        print("5. Salir del programa")

        opcion = input("Seleccione una opción (1 - 5): ").strip()

        if opcion == "1":
            consultar_mpu()

        elif opcion == "2":
            consultar_sdm()

        elif opcion == "3":
            # Demostración integrada con datos simulados
            # del Escenario 4
            historial_freq = [60.1, 59.9, 60.0, 59.6, 60.4]
            validar_frecuencia_red(historial_freq)

        elif opcion == "4":
            # Demostración integrada con el algoritmo
            # optimizado de la Tarea 4
            temps = [110.5, 112.3, 115.8, 111.2, 118.4]
            resultado = filtrar_ruido_termico(temps)
            print(f"Lecturas procesadas: {len(resultado)}")
            print(
                f"Último promedio estable: "
                f"{resultado[-1]:.2f} °C\n"
            )

        elif opcion == "5":
            print(
                "Cerrando el sistema integrado. "
                "¡Mucho éxito con la entrega, pa!"
            )
            break

        else:
            print("[ERROR] Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu_principal()