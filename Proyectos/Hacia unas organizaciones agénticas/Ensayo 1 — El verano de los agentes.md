# El verano de los agentes
### Parte I — Rappi y 30X buscan la misma persona

Pedro Franceschi, cofundador de Brex, el brasileño que a los 14 años hackeó el sistema de tickets del metro de São Paulo, gestiona su empresa a través de un sistema de agentes que él llama Lemon Pie: ingiere su email, su Slack, sus documentos y sus reuniones, procesa todas esas señales en paralelo y le entrega un resumen con los puntos que importan y los pasos a seguir. Hay además un módulo que llama "auto-resolver" que toma esas tareas y las ejecuta automáticamente usando el contexto de sus conversaciones recientes. Cuando Granola, una herramienta de transcripción, escucha una reunión y genera un punto de acción, Lemon Pie lo ingiere y lo resuelve antes de que Franceschi tenga que pensar en él. En sus propias palabras: *"I use it personally to do everything at this point. I literally run Brex through OpenClaude right now."*

Más revelador es lo que construyeron en Brex para el área de reclutamiento. Crearon un agente llamado Jim, con perfil propio en Slack y correo corporativo, que interactúa con los equipos como lo haría cualquier colega. En algún punto, un reclutador le pidió a Jim que revisara si un currículum parecía fabricado. Jim no tenía esa capacidad, pero la generó usando las herramientas disponibles, sin que nadie le escribiera una línea de código para ese propósito. Franceschi lo describe así: *"The agent looked at that and actually built a capability of screening a resume and understanding if it was fabricated or not. And that was never coded by anyone."*

---

**[INPUT SIMÓN BORRERO / INPUT RAPPI]**

---

Jack Dorsey construyó en Block (la empresa que opera Cash App y Square) una tesis que parte de una observación sobre para qué sirven las capas de gestión en una organización. La mayor parte de esa jerarquía existe para transmitir información: de arriba hacia abajo las prioridades, de abajo hacia arriba el estado de las cosas. Cuando se pueden ingerir todos los artefactos diarios de una empresa, los mensajes, el código, los documentos, las reuniones, y poner una inteligencia que los procesa en tiempo real, esa función de transmisión queda obsoleta. Lo que Dorsey describe es llegar a un punto donde se pueden construir modelos del mundo para empresas: *"treat the company as a mini AGI."* Cualquier empleado puede consultar directamente la inteligencia acumulada de la organización sin pasar por ningún filtro de gestión.

La consecuencia que más le interesa es la amplificación de los constructores: los ingenieros, diseñadores y vendedores que, dotados de agentes, pueden asumir el trabajo que antes requería un equipo de 10. *"They're augmented because they have access to agents. So one person can potentially do the work or explore the breadth that it would take a team or ten people to do in the past."*

---

**[INPUT SIMÓN BORRERO / INPUT RAPPI]**

---

En 30X detectamos la misma dinámica desde el ángulo de nuestro modelo de negocio. Operamos en educación ejecutiva, una categoría donde la diferenciación la generan la experiencia, la comunidad y los resultados profesionales de los alumnos, y los tres dependen de la calidad de cada interacción: el lead que pregunta a las 11 de la noche, el alumno que se atrasó dos semanas, el mentor que llega sin contexto del grupo. Esas interacciones hoy se atienden bien, pero doblar el número de alumnos requiere casi doblar el equipo de soporte, los community managers y los SDRs.

Nuestra apuesta es una red de seis agentes especializados donde cada proceso operativo tiene un agente como primera línea y un humano como capa de juicio y decisión sensible. Uno que entrega a cada mentor un expediente completo del grupo 24 horas antes de cada sesión. Uno que califica y responde leads en menos de 60 segundos en cualquier canal. Uno que atiende consultas de alumnos a cualquier hora. Uno que detecta señales de riesgo en las cohortes antes de que escalen. El diferenciador es el contexto que le damos a cada uno: el perfil completo de un alumno construido desde su primera interacción, con sus sesiones, sus mentores, sus conversaciones y sus objetivos declarados. Un agente con ese contexto conoce a cada persona desde el primer mensaje; el modelo de IA que usemos por debajo es fungible y puede cambiarse cuando aparezca uno mejor.

---

**[INPUT SIMÓN BORRERO / INPUT RAPPI]**

---

Lo que la experiencia de 30X, de Brex y de Block tiene en común es una conclusión que surge de haberlo integrado en operaciones reales: la transición hacia organizaciones agent-first es ante todo un ejercicio de diseño organizacional. Las preguntas que importan son qué agente actúa primero en cada proceso, qué tipo de decisiones se le delegan y cuáles permanecen en manos humanas, y cómo se construye la confianza necesaria para que un equipo opere con esa lógica sin paralizarse.

Por eso tanto en Rappi como en 30X estamos buscando AI engineers con un perfil específico: personas que entiendan cómo construir agentes que funcionen en organizaciones en producción, con procesos vivos y usuarios que no van a leer documentación técnica. La brecha entre un agente que funciona en un entorno controlado y uno que genera valor sostenible en producción la cierra el criterio humano, y ese criterio es lo que escasea.

Si te reconocés en ese perfil, escribime.
