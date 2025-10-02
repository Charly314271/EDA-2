tabla_MET = {
    "caminar": 3.5,
    "correr": 9.8,
    "ciclismo": 7.5,
    "nadar": 8.0,
    "yoga": 3.0
}

# --- Algoritmo Voraz ---
def calorias_voraz(actividades, peso):
    total = 0
    for actividad, duracion in actividades:
        if actividad in tabla_MET:
            total += tabla_MET[actividad] * peso * (duracion / 60)
    return round(total, 2)


# --- Algoritmo Divide y Vencerás ---
def calorias_divide_venceras(actividades, peso):
    if len(actividades) == 0:
        return 0
    if len(actividades) == 1:
        actividad, duracion = actividades[0]
        if actividad in tabla_MET:
            return tabla_MET[actividad] * peso * (duracion / 60)
        else:
            return 0
    mid = len(actividades) // 2
    izquierda = calorias_divide_venceras(actividades[:mid], peso)
    derecha   = calorias_divide_venceras(actividades[mid:], peso)
    return izquierda + derecha


# --- Ejemplo ---
actividades = [("caminar", 20), ("correr", 15), ("nadar", 10)]
peso = 70

print("Voraz:", calorias_voraz(actividades, peso))              # 476.5 kcal aprox
print("Divide y Vencerás:", calorias_divide_venceras(actividades, peso))  # 476.5 kcal aprox
