import json
import os

# Guardar en archivo JSON
RUTA_DB = os.path.join('data', 'data.json')

def _load_data():

    if not os.path.exists(RUTA_DB):

        os.makedirs(os.path.dirname(RUTA_DB), exist_ok=True)

        with open(RUTA_DB, 'w', encoding='utf-8') as f:
            json.dump([], f)
        
        return []
    
    with open(RUTA_DB, 'r', encoding='utf-8') as f:
        return json.load(f)

def _insert_data(drivers_data):

    with open(RUTA_DB, 'w', encoding='utf-8') as f:
        json.dump(drivers_data, f, indent=4, ensure_ascii=False)

def inser_data(data):

    # Cargar datos existentes
    drivers_data = _load_data()

    # Agregar nuevo dato
    drivers_data.append(data)

    # Guardar todo nuevamente
    _insert_data(drivers_data)

def process_driver(driver_id, plate, alcohol_level):

    if alcohol_level <= 0.5:
        estado = "Embriaguez ligera"
        multa = "C$ 2500"
        sancion = "Retención de licencia por 3 meses"

    elif alcohol_level <= 2:
        estado = "Embriaguez"
        multa = "C$ 3500"
        sancion = "Retención de licencia por 6 meses"

    else:
        estado = "Embriaguez extrema"
        multa = "C$ 5000"
        sancion = "Retención de licencia por 1 año o cancelación de licencia"

    # Lista donde se almacenarán todos los registros
    data = {
        "ID del conductor": driver_id.upper(),
        "Placa del coche": plate.upper(),
        "Nivel de Alcohol": alcohol_level,
        "Estado": estado,
        "Multa": multa,
        "Sanción": sancion
    }

    return data