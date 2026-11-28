# Metodología

## 1. Datos de entrada

Se utiliza una secuencia de ADN ficticia de 12 nucleótidos,
almacenada en el archivo data/secuencia.txt.

## 2. Procesamiento

El programa está desarrollado en Python y realiza las
siguientes operaciones:

- Lectura del archivo de entrada.
- Conversión de la secuencia a mayúsculas.
- Cálculo de la longitud de la secuencia.
- Conteo de adenina, timina, citosina y guanina.
- Cálculo del porcentaje de contenido GC.

## 3. Cálculo del contenido GC

El contenido GC se obtiene dividiendo la suma de guaninas
y citosinas entre la longitud total de la secuencia,
multiplicando el resultado por 100.

## 4. Resultados obtenidos

| Variable | Resultado |
|---|---:|
| Longitud | 12 |
| Adenina | 4 |
| Timina | 3 |
| Citosina | 2 |
| Guanina | 3 |
| Contenido GC | 41.67% |

## 5. Limitaciones

El programa tiene fines educativos y utiliza una secuencia
ficticia. Está diseñado para secuencias no vacías, de una
sola línea y compuestas por los nucleótidos A, T, C y G.

No se utilizan datos clínicos ni información de pacientes.
