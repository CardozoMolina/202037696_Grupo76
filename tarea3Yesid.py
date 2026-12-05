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
 
ciclos = 0 
conteo_ciclos = 10 
 
while ciclos < conteo_ciclos: 
  
 entrada = input ("Intruduzca direccion del sensor(o 'salir'): ").strip() 
  
 if entrada.lower() == "salir": 
     print("Saliendo del programa.") 
     break 
 ciclos += 1 
 datos = sensor_sdm.get(entrada) 
 
 if datos is not None: 
      
    print(f"Dirección: {entrada}") 
    for campo, valor in datos.items(): 
     print(f"{campo}: {valor}")  
 else : 
    print ("Direccion no encontrada ")
