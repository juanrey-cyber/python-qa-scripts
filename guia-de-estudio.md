# Guía de estudio — Python para QA

**Para Modo. En simple, para defenderlo en una entrevista en vivo.**

## Las 4 ideas (en simple)

### 1. Un script es una herramienta pequeña que hace un trabajo
No es un programa gigante: lee algo, lo revisa y te dice el resultado. `log_analyzer.py` lee un log y cuenta; `api_validator.py` pide usuarios a una API y revisa cada uno; `report_generator.py` escribe el reporte. Cada script hace UNA cosa y la hace bien.

### 2. Un test es una pregunta con respuesta conocida
Un test dice: "si le doy ESTO, tiene que salir ESTO". Ejemplo: si el log tiene 2 errores iguales, el resumen tiene que decir `count: 2`. Si el test pasa, el código hace lo que dice; si falla, algo se rompió. Por eso **ningún script va sin tests**: sin tests, no sabes si funciona.

### 3. `pytest` corre los tests y te dice cuáles pasaron
- Los tests viven en `tests/` y se llaman `test_*.py`.
- `pytest -v` los corre todos y muestra PASSED o FAILED uno por uno.
- `tmp_path` es un truco de pytest: te da una carpeta temporal para crear archivos de prueba sin ensuciar el repo.
- Un "fake" es un objeto inventado que se hace pasar por algo real: en los tests de la API, `FakeResponse` finge ser la respuesta del servidor, así el test no necesita internet.

### 4. Validar una API es revisar campo por campo
No basta con que la API responda 200: hay que revisar que cada registro tenga lo que la app necesita (id número, email con @, ciudad presente). Eso es lo mismo que hace la colección de Postman, pero en código. Un registro malo se reporta con el problema exacto, no con "no funciona".

## Preguntas típicas de entrevista (con respuesta corta)

**¿Qué es pytest?**
La herramienta estándar para correr tests en Python. Escribes funciones que empiezan con `test_`, pytest las encuentra, las corre y te dice cuáles pasaron y cuáles fallaron.

**¿Por qué cada script tiene tests?**
Porque un script sin tests es una promesa sin comprobar. Con tests, si cambio algo y se rompe otra cosa, el test me avisa en segundos.

**¿Cómo pruebas código que llama a una API sin depender de internet?**
Inyecto la función que hace la petición (el parámetro `get` en `fetch_users`) y en el test paso un fake que devuelve datos fijos. El test corre siempre igual, con o sin internet.

**¿Qué es un `tmp_path`?**
Una carpeta temporal que pytest crea para cada test y borra después. Sirve para probar funciones que leen o escriben archivos sin tocar archivos reales.

**¿Cómo reportas un fallo que encontraste?**
Con el dato exacto: qué registro, qué campo, qué esperaba y qué llegó. En este repo, el reporte Markdown hace eso: "user id=2: email is missing or not an email".

## 3 ejercicios (sin mirar los tests)

1. Corre `pytest -v`. Tienen que salir 18 passed, 0 failed. Luego rompe un test a propósito (cambia un 2 por un 3 en `test_log_analyzer.py`) y mira cómo se ve un fallo. Devuélvelo después.
2. Añade una línea nueva al `data/sample.log` con un ERROR nuevo ("Disk full") y corre el CLI: `python scripts/log_analyzer.py data/sample.log`. El top de errores tiene que cambiar.
3. Añade un test nuevo en `test_api_validator.py`: un usuario con `name` vacío tiene que reportar el problema "name is missing or empty". Si lo haces, ya sabes escribir tests, no solo correrlos.

## Cómo defenderlo en vivo (cuando llegue la entrevista)

1. Abre la terminal y corre `pytest -v`: 18 tests en verde, en menos de un segundo.
2. Corre el CLI del log y explica el resultado: 20 líneas, 4 errores, el más repetido es "Database connection failed" 3 veces.
3. Explica el fake: "los tests de la API no necesitan internet porque inyecto un fetcher falso; la validación real contra la API en vivo también la corrí y dio 10 de 10 válidos".
4. Di la verdad: "Es práctica con datos sintéticos y una API de demo, mientras aprendo Python para QA. Lo que sí es real: los scripts, los tests y que corren en verde."
5. Si preguntan por algo que no sabes: "Eso todavía no lo he hecho, pero sé dónde está en el repo y lo aprendo en la semana del proceso." Nunca inventes un skill.
