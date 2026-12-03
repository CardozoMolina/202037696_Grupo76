import time
temperatura = 130
sistema_activo = True 
ciclos = 10
conteo_ciclos = 20
time.sleep  (0.2)


while sistema_activo and ciclos < conteo_ciclos:
    if temperatura > 130:
        print("La temperatura es demasiado alta. Alarma activada.")
        sistema_activo = False
    elif temperatura > 121:
        print(f"Estado: Enfriamiento activo - Temperatura: {temperatura}°C")
        temperatura -= 3
    elif temperatura >= 115:
        print(f"Estado: Estable - Temperatura: {temperatura}°C")
        temperatura += 1
    else:
        print(f"Estado: Calentamiento activo - Temperatura: {temperatura}°C")
        temperatura += 2
        
    ciclos += 1

    time.sleep(0.07)




