# Análisis de secuencias de ADN mediante Python

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Git](https://img.shields.io/badge/Git-Control_de_versiones-orange)
![License](https://img.shields.io/badge/Licencia-MIT-green)
![Estado](https://img.shields.io/badge/Estado-Funcional-brightgreen)

## Información académica

| Concepto | Descripción |
|---|---|
| Universidad | Universidad Internacional de La Rioja (UNIR México) |
| Programa | Maestría en Bioinformática |
| Asignatura | Introducción a la Programación Científica |
| Actividad | GitHub: Crear un repositorio. Control de versiones |
| Autor | Jorge Abril Landell |
| Año | 2026 |

## Introducción

La bioinformática permite aplicar herramientas computacionales
al estudio y análisis de información biológica. Una de sus
aplicaciones fundamentales es el análisis de secuencias de ADN.

Este proyecto presenta un ejercicio introductorio de programación
científica mediante Python, incorporando Git y GitHub como
herramientas de organización, documentación y control de versiones.

## Objetivo general

Desarrollar un proyecto introductorio de bioinformática para
analizar secuencias de ADN mediante Python, aplicando herramientas
de control de versiones.

## Objetivos específicos

- Crear y configurar un repositorio en GitHub.
- Organizar los archivos mediante una estructura de directorios.
- Calcular la longitud de una secuencia de ADN.
- Identificar la frecuencia de los cuatro nucleótidos.
- Determinar el porcentaje de contenido GC.
- Documentar y registrar los cambios del proyecto mediante Git.

## Herramientas utilizadas

- Python 3.14.7
- Git
- GitHub
- Terminal Bash
- Markdown
- Microsoft Windows

## Estructura del repositorio

```
analisis-secuencias-adn/
├── data/
│   └── secuencia.txt
├── docs/
│   └── metodologia.md
├── scripts/
│   └── analisis.py
├── .gitignore
├── LICENSE
└── README.md
```

| Directorio | Contenido |
|---|---|
| data | Secuencia de ADN utilizada como dato de entrada. |
| docs | Metodología, resultados y limitaciones. |
| scripts | Código fuente desarrollado en Python. |

## Instrucciones de uso

### 1. Clonar el repositorio

```bash
git clone https://github.com/jorgealandell/analisis-secuencias-adn.git
```

### 2. Ingresar al directorio

```bash
cd analisis-secuencias-adn
```

### 3. Ejecutar el programa

```bash
python scripts/analisis.py
```

El programa utiliza únicamente bibliotecas estándar de Python,
por lo que no requiere instalar dependencias adicionales.

## Resultados

Se utilizó la siguiente secuencia ficticia de ADN:

```
ATGCGTACGTAA
```

Los resultados obtenidos durante la ejecución fueron:

| Indicador | Resultado |
|---|---:|
| Longitud de la secuencia | 12 nucleótidos |
| Adenina (A) | 4 |
| Timina (T) | 3 |
| Citosina (C) | 2 |
| Guanina (G) | 3 |
| Contenido GC | 41.67% |

El contenido GC representa la proporción de guanina y citosina
respecto a la longitud total de la secuencia.

## Control de versiones

El desarrollo del proyecto se organizó mediante commits
descriptivos que permiten identificar las diferentes etapas
de incorporación de datos, programación y documentación.

## Limitaciones

El proyecto tiene fines exclusivamente educativos.
Utiliza una secuencia ficticia, no vacía, de una sola línea
y compuesta por los nucleótidos A, T, C y G.

No contiene información clínica ni datos personales de pacientes.

## Documentación adicional

La metodología completa se encuentra disponible en:

[Metodología del proyecto](docs/metodologia.md)

## Recursos de consulta

- [Documentación oficial de Python](https://docs.python.org/3/)
- [Documentación oficial de Git](https://git-scm.com/doc)
- [Documentación oficial de GitHub](https://docs.github.com/)

## Licencia

Este proyecto se distribuye bajo la licencia MIT.
Consulta el archivo [LICENSE](LICENSE) para más información.
