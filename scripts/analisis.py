# Analisis de secuencias de ADN

from pathlib import Path

# Lectura de la secuencia
ruta = Path(__file__).resolve().parent.parent / "data" / "secuencia.txt"
secuencia = ruta.read_text().strip().upper()

# Calculo de la longitud
longitud = len(secuencia)

# Conteo de nucleotidos
adenina = secuencia.count("A")
timina = secuencia.count("T")
citosina = secuencia.count("C")
guanina = secuencia.count("G")

# Calculo del contenido GC
contenido_gc = (guanina + citosina) / longitud * 100

# Presentacion de resultados
print("ANALISIS DE SECUENCIA DE ADN")
print("----------------------------")
print("Secuencia:", secuencia)
print("Longitud:", longitud, "nucleotidos")
print("Adenina:", adenina)
print("Timina:", timina)
print("Citosina:", citosina)
print("Guanina:", guanina)
print(f"Contenido GC: {contenido_gc:.2f}%")
