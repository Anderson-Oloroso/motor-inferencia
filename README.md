# Motor de Inferencia en Python 👾
### Nombre: Henrik Anderson Oloroso García
### Ultima modificacion: 12/06/2026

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
_Nivel 1  Agregar reglas: Agrega 3 reglas nuevas al sistema. Inventa nuevos síntomas y diagnósticos. Verifica que la equiparación las detecte correctamente con pruebas manuales._ **Agregué 5 registros adicionales a la base del conocimiento y sus respectivs preguntas**


_Nivel 2 — Múltiples diagnósticos: Modifica el motor para que retorne TODOS los diagnósticos posibles ordenados por confianza, en lugar de solo el de mayor confianza. El usuario puede ver el ranking completo._ **Modifiqué la funcion para mostrar un solo diagnótico y ahora muestra todos los diagnosticos en orden de confianza**

### Reflexion:
1. ¿Cuál es la diferencia principal entre un sistema experto y un programa de software tradicional? _Un sistema experto toma decisiones explicables y maneja incertidumbre. Un software tradicional ejecuta procesos y funciones concretas y para cambiar algo se requiere modificar el código._

2. ¿Por qué se dice que los sistemas expertos tienen conocimiento separado de su motor de razonamiento? ¿Cuál es la ventaja de esto?_Su principal ventaja es que se le puede agregar mucha mas informacion solamente modificando la base de conocimiento lo cual favorece el hecho de no ir y modificar ninguna parte del codigo._

3. ¿Qué es la base de hechos y en qué se diferencia de la base de conocimiento? _En la base de hechos se almacenan los datos que se consideran reales o verdaderos y en cambio en la base del conocimiento se almacenan la base de hechos, mas las reglas, ontologias y relaciones que explican como interpretar esos hechos._

4. ¿Qué significa que un sistema experto pueda "explicar su razonamiento"? ¿Por qué esto es importante en medicina o derecho? _Dado que esta construido a base de reglas y condiciones, osea es como causa-consecuencia, por ende da su resolucion en base a su relacion con sus reglas predefinidas de una forma comprensible. Su importancia radica en la confianza y la capacidad de verificar las decisiones y ayuda en la informacion y en manejar incertidumbre mediante justificanres claros._

5. ¿Por qué fracasaron comercialmente los sistemas expertos en los años 90? Menciona al menos 3 razones. _1) Coste y dificultad, 2) Escalabilidad y mantenimiento 3) Rendimiento y limitaciones técnicas_
 
6. Dada la siguiente regla: SI (fiebre AND tos) OR perdida_olfato ENTONCES sospecha_covid y los hechos: {fiebre=True, tos=False, perdida_olfato=True} — ¿Se activa la regla? ¿Por qué? _NSi se activa la regla, debido a que perdidaOlfato = true, y la regla dice que si al menos una de las 2 condiciones se cumplan, por ende, es verdadera_

7. Completa la tabla de verdad para la expresión (A AND NOT B) OR (NOT A AND B) para todos los valores posibles de A y B.

| A | B | NOT B | NOT A | A AND NOT B | NOT A AND B | (A AND NOT B) OR (NOT A AND B) |
|---:|---:|:-----:|:-----:|:------------:|:------------:|:-------------------------------:|
| F | F | V | V | F | F | F |
| F | V | F | V | F | V | V |
| V | F | V | F | V | F | V |
| V | V | F | F | F | F | F |

8. ¿Cuál es la diferencia entre encadenamiento hacia adelante y hacia atrás? Da un ejemplo de una situación real donde usarías cada uno. _Encadenamiento hacia adelante: data-driven; parte de hechos y deriva conclusiones aplicando reglas hasta encontrar resultados. Ejemplo: triage médico que infiere diagnósticos desde síntomas.Encadenamiento hacia atrás: goal-driven; parte de una hipótesis y busca reglas/condiciones que la prueben consultando hechos. Ejemplo: comprobar elegibilidad para una prestación buscando que se cumplan los requisitos._

9. Diseña 3 reglas IF-THEN para un sistema experto que asesore a estudiantes sobre qué lenguaje de programación aprender primero, basándose en su objetivo (desarrollo web, análisis de datos, desarrollo de videojuegos). 
- *SI objetivo = desarrollo_web ENTONCES recomendar = "JavaScript (HTML/CSS junto con JS)" Y motivo = "es el lenguaje estándar en navegadores, amplia demanda y rápido para crear aplicaciones web".*
- *SI objetivo = análisis_de_datos ENTONCES recomendar = "Python" Y motivo = "bibliotecas maduras (pandas, NumPy, scikit‑learn), sintaxis simple y fuerte comunidad en ciencia de datos".*
- *SI objetivo = desarrollo_de_videojuegos ENTONCES recomendar = "C# (usar Unity) o C++ (para motores AAA)" Y motivo = "C# + Unity permite prototipado rápido y amplia base indie; C++ ofrece máximo rendimiento en motores profesionales".*

10. Dibuja la red de inferencia correspondiente a las 3 reglas que diseñaste en la pregunta anterior. 
![alt text](image.png)

11. ¿Qué problema de diseño podría surgir si dos reglas tienen exactamente las mismas condiciones pero conclusiones diferentes? ¿Cómo lo resolverías? _El problema se llama **contradiccion o conflicto de reglas** y provoca indeterminismo, haciendo que el sistema genere respuestas impredecibles o lógicas erróneas al no saber cuál conclusión aplicar ante los mismos datos. Para resolverlo, la base de conocimientos se debe corregir añadiendo condiciones más específicas (AND) que diferencien ambos escenarios, asignando prioridades numéricas a las reglas para que el motor de inferencia sepa cuál tiene preferencia, utilizando factores de certeza para ofrecer ambas opciones con un porcentaje de probabilidad, o simplemente fusionando las conclusiones en una sola regla si estas son complementarias y no excluyentes._


