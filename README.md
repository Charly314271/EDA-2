
# Modelo Matemático de la Calculadora de Calorías

El cálculo de las calorías quemadas se basa en el concepto de **MET (Metabolic Equivalent of Task)**.  
Un MET mide el gasto energético relativo de una actividad física en comparación con estar en reposo.  

---

## 🔢 Fórmula base  

La energía consumida en una actividad se estima como:  

```math
C = MET \cdot W \cdot \frac{t}{60}
````

donde:

* (C): calorías quemadas durante la actividad.
* (MET): valor asociado a la intensidad de la actividad.
* (W): peso del usuario en kilogramos (kg).
* (t): duración de la actividad en minutos.

---

## 📊 Caso de múltiples actividades

Si la sesión contiene varias actividades ( a_1, a_2, \dots, a_n ), con tiempos ( t_1, t_2, \dots, t_n ), el total de calorías quemadas se obtiene como la **suma de contribuciones individuales**:

```math
C_{total} = \sum_{i=1}^n \left( MET(a_i) \cdot W \cdot \frac{t_i}{60} \right)
```

---

## ⚡ Interpretación algorítmica (Voraz)

El modelo es **lineal y aditivo**, lo que permite un enfoque **voraz (greedy)**:

* Se calcula el aporte calórico de cada actividad (C_i) de forma inmediata.
* Se actualiza el acumulado parcial:

```math
C_{total}^{(k)} = C_{total}^{(k-1)} + C_i
```

hasta recorrer todas las actividades.

Esto garantiza que las decisiones locales (sumar la contribución de cada actividad en el momento) son también globalmente óptimas.

```




