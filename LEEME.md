# Triage CSV · Práctica para seis días

El operador recibe un listado de incidentes. Quiere decidir por dónde empezar y qué filas requieren corrección. Trabajá con datos ficticios y un archivo por ejecución. Las pruebas fallan al principio porque faltan dos funciones en triage.py. La lectura y la presentación ya están escritas. No toques las pruebas para forzar un resultado.

## Día 1 · Contrato de prioridad

Abrí la carpeta descomprimida en VS Code y usá la terminal allí. Necesitás Python 3.10 o posterior. En Windows podés sustituir python por py si es el comando de tu instalación.

1. En triage.py, reemplazá el primer raise NotImplementedError. Los parámetros son enteros de 1 a 3. Para otros valores, incluidos booleanos, lanzá ValueError. Pista: type(valor) is int distingue un entero de un booleano.
2. El impacto representa el alcance (persona, equipo, empresa). La urgencia expresa cuánto puede esperar (días, hoy, inmediato). Multiplicá ambos. Devolvé una tupla. Para 1 o 2 es Baja, 3 o 4 Media, 6 Alta y 9 Crítica. Respetá mayúsculas y tildes.
3. Antes de ejecutar, predecí los resultados para (2,3) y (4,1). ¿Por qué validar antes de multiplicar?
4. Ejecutá solo las dos primeras pruebas.

~~~bash
python -m unittest test_triage.Pruebas.test_matriz test_triage.Pruebas.test_fuera_de_rango -v
~~~

## Días 2 y 3 · Lote

Reemplazá el segundo raise NotImplementedError. La función procesar recibe un iterable de diccionarios con valores de texto. Devolvé (cola, conteo, avisos).

- Iniciá una lista vacía para cola, un Counter() para conteo, una lista para avisos y un set() de IDs vistos. Usá enumerate(filas, start=2) para contar desde la primera fila de datos.
- Quitá espacios al inicio y final de los campos y convertí el ID a mayúsculas. Rechazá una fila si falta un campo, sobran columnas, si el ID o la descripción quedan vacíos o si los valores numéricos no son los textos 1, 2 o 3. DictReader puede devolver None en campos ausentes y usar la clave None para columnas extra.
- Si es inválida, incrementá conteo["invalidas"], agregá un aviso con fila y motivo y seguí. Si es válida pero ya viste el ID, usá "duplicadas", avisá y preservá la primera versión válida.
- Para cada alta convertí los números a int y llamá a prioridad. Guardá el ID en el conjunto, incrementá "aceptadas" y agregá a cola un diccionario con id, descripcion, puntaje y prioridad. Un ejemplo esperado es {"id":"T01","descripcion":"Correo del equipo","puntaje":6,"prioridad":"Alta"}.
- Ordená por puntaje descendente y, para empates, ID ascendente. Pista: la clave es el par (-puntaje, id). Una entrada vacía devuelve la cola vacía, el contador sin altas y una lista vacía de avisos.

~~~bash
python -m unittest -v
python triage.py
~~~

Comprobá que informe.txt contiene primero T02 y después T01. Esperá 2 altas, 1 duplicado y 1 inválida. Cada ejecución reemplaza informe.txt y comienza de cero. La suma de categorías debe coincidir con la cantidad de filas leídas.

## Días 4 a 6 · Comprobar y defender

4. Agregá una prueba propia. Sugerencia: dos IDs distintos con el mismo texto son dos tickets. Probá una descripción entre comillas con una coma en el CSV. Guardá una copia del original.
5. Escribí README.md en inglés. Explicá problema, cómo ejecutarlo, resultado observado, limitaciones y asistencia recibida. Dibujá la propuesta para Microsoft: archivo recibido → validación → derivación → informe. Etiquetá como diseño lo que no ejecutaste.
6. Ensayá en 90 segundos y pedí una objeción. ¿Qué pasa si llega una corrección con el mismo ID? ¿Y si un caso individual impide pagar los sueldos? Practicá cómo cambiarías la solución sin inventar datos sobre el cliente.

## Git

Hacé un commit del punto de partida y otro tras cada avance comprobado. Antes de confirmar revisá git status y git diff --staged. Conservá la solución de referencia fuera de tu repositorio. No publiques datos de terceros.
