# Proyecto de Demostración - Calculadora

Este es un proyecto de ejemplo creado para demostrar las capacidades de Claude Code.

## Características

- Operaciones matemáticas básicas (suma, resta, multiplicación, división)
- Operaciones avanzadas (potencia, factorial)
- Suite completa de tests con pytest
- Manejo de errores (división por cero, factorial de negativos)

## Estructura del Proyecto

```
.
├── calculadora.py          # Módulo principal con las funciones
├── test_calculadora.py     # Tests unitarios
└── README.md              # Este archivo
```

## Uso

### Ejecutar el programa

```bash
python calculadora.py
```

### Ejecutar los tests

```bash
pytest test_calculadora.py -v
```

## Funciones Disponibles

- `sumar(a, b)` - Suma dos números
- `restar(a, b)` - Resta dos números
- `multiplicar(a, b)` - Multiplica dos números
- `dividir(a, b)` - Divide dos números (con validación)
- `potencia(base, exponente)` - Calcula potencias
- `factorial(n)` - Calcula el factorial

## Demostración de Capacidades

Este proyecto demuestra:

1. **Creación de archivos** - Múltiples archivos Python y documentación
2. **Escritura de código** - Código limpio y bien documentado
3. **Testing** - Suite completa de tests unitarios
4. **Manejo de errores** - Validación y excepciones apropiadas
5. **Git operations** - Commits y push automáticos
6. **Ejecución de código** - Demostración en vivo

---

Generado con Claude Code
