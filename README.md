# Motor de Inferencia en Python 👾

## Sistema experto de PC
### Componente 1: Base de conocimiento 🚀
En este componente se encuentran alamcenados todos los posibles diagnósticos dentro de un arreglo, que contienen sus identificadores, sus descripciones, condiciones, conclusiones y confianza del diagnostico.

### Componente 2: Base de hechos ✅
En este componente solo es donde se guardan los sintomas detectados a lo largo de la ejecucion del programa, para posteriormente, asimilarlos en la base del conocimiento, y asi brindar las posibles soluciones ordenades por confianza mayor.

### Componente 3: Motor de inferencia 📝
En el motor de inferencia se realizaban las validaciones de las reglas en base a las preguntas y guardaba las respuestas para posteriormente buscarlas en la base del conocimiento para poder brindar la solucion.

### Componente 4: Interfaz de explicación 🔅
En esta parte esta el codigo para mostrar la ventana del diagnostico principal, las reglas aplicadas, las recomendaciones y su confianza, ademas manda a llamar la funcion de mostrar ranking completo ya ordenado del mayor al menor en confianza.

### Componente 5: Interfaz de usuario 💻 
Aqui estan todas las posibles preguntas para hacerle al usuario y en base a ellas se mustran las preguntas una a una, aqui hay una funcion que manda a llamar al resto y en base a las reglas de los sintomas, empieza a descartar las preguntas que se vuelven irrelevantes para no mostrar preguntas que quizas ya no tengan sentido, sino agrega los sintomas a la base_de_hechos. Luego invoca la funcion inferir con el set consolidado.


### Modificaciones:
- Funcion mostrar_ranking_completo():
Esta funcion es la encargada de mostrar todos los diagnosticos y ordenarlas por fiabilidad.
- Funcion consultar_guiado(): 
En esta funcion se trabajaba la busqueda de las reglas que aun tienen posibilidades de cumplirse y descarta las que no tienen posibilidades de cumplirse, y agrega los sintomas encontrados para despues buscarlos y posteriormente inferirlos.

### Desafios implementados:
_Nivel 1 — Agregar reglas: Agrega 3 reglas nuevas al sistema. Inventa nuevos síntomas y diagnósticos. Verifica que la equiparación las detecte correctamente con pruebas manuales._

_Nivel 2 — Múltiples diagnósticos: Modifica el motor para que retorne TODOS los diagnósticos posibles ordenados por confianza, en lugar de solo el de mayor confianza. El usuario puede ver el ranking completo._

### Reflexion:
1. ¿Cuál es la diferencia principal entre un sistema experto y un programa de software tradicional?
2. ¿Por qué se dice que los sistemas expertos tienen conocimiento separado de su motor de razonamiento? ¿Cuál es la ventaja de esto?
3. ¿Qué es la base de hechos y en qué se diferencia de la base de conocimiento?
4. ¿Qué significa que un sistema experto pueda "explicar su razonamiento"? ¿Por qué esto es importante en medicina o derecho?
5. ¿Por qué fracasaron comercialmente los sistemas expertos en los años 90? Menciona al menos 3 razones.
6. Dada la siguiente regla: SI (fiebre AND tos) OR perdida_olfato ENTONCES sospecha_covid y los hechos: {fiebre=True, tos=False, perdida_olfato=True} — ¿Se activa la regla? ¿Por qué?
7. Completa la tabla de verdad para la expresión (A AND NOT B) OR (NOT A AND B) para todos los valores posibles de A y B.
8. ¿Cuál es la diferencia entre encadenamiento hacia adelante y hacia atrás? Da un ejemplo de una situación real donde usarías cada uno.
9. Diseña 3 reglas IF-THEN para un sistema experto que asesore a estudiantes sobre qué lenguaje de programación aprender primero, basándose en su objetivo (desarrollo web, análisis de datos, desarrollo de videojuegos).
10. Dibuja la red de inferencia correspondiente a las 3 reglas que diseñaste en la pregunta anterior.
11. ¿Qué problema de diseño podría surgir si dos reglas tienen exactamente las mismas condiciones pero conclusiones diferentes? ¿Cómo lo resolverías?

