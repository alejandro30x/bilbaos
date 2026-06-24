# La anatomía del cambio
### Parte II — Lo que cambia proceso a proceso cuando el agente actúa primero

Jack Dorsey describió una escena concreta sobre cómo cambiaron las reuniones en Block que resume mejor que cualquier definición abstracta lo que significa operar de otra manera. Los equipos ya no llegan con presentaciones ni documentos para revisar juntos. Llegan con prototipos funcionales generados con herramientas de inteligencia artificial, y porque pueden modificarlos en tiempo real durante la conversación, las reuniones pasaron de ser sesiones de aprobación a conversaciones sobre lo que se está construyendo mientras se construye. *"Everyone is bringing a prototype that they built, which is pretty amazing... And because they can actually modify it in real time, we can have a conversation around what they're actually building in real time."*

Cuando el paso de "idea" a "prototipo funcional" toma horas en lugar de semanas, el costo de probar una suposición cae hasta hacerse casi irrelevante, y las organizaciones que operan así desarrollan una velocidad de aprendizaje cualitativamente distinta.

---

**[INPUT SIMÓN BORRERO / INPUT RAPPI]**

---

Dorsey va más lejos todavía con lo que describe para los clientes de Cash App. En lugar de esperar a que el usuario tome una decisión sobre sus finanzas, el sistema usa los datos transaccionales disponibles para anticiparla. *"Based on that, we can actually prompt our customers instead of waiting for them to prompt us... how do we make sure that they can pay the rent and they can pay their Spotify bill and they can pay their kids allowance? And this is all sequenced in a way that allows them to never go to zero, never go negative and have some cushion."* El sistema busca al cliente en lugar de esperar a que el cliente lo busque. Esa inversión de la relación, donde el producto actúa sobre el contexto acumulado en lugar de responder a comandos explícitos, es hacia donde apuntan todas las organizaciones que están construyendo agentes con datos propios.

---

**[INPUT SIMÓN BORRERO / INPUT RAPPI]**

---

En 30X, la transformación operativa que estamos diseñando parte de la misma pregunta aplicada a cada proceso del negocio: ¿qué agente lo intenta primero y cuándo escala a un humano? El equipo de ventas hoy califica leads manualmente. Un agente de calificación puede responder ese primer mensaje en menos de 60 segundos a cualquier hora, calificar al prospecto con un modelo que mejora con cada conversación, agendar una llamada si pasa el umbral, y proponer la actualización en el CRM para que un humano la apruebe. Los vendedores siguen siendo los que cierran. La diferencia es que llegan a esas conversaciones sin haber gastado su atención en el trabajo que puede automatizarse.

Para el equipo de acompañamiento de alumnos, la lógica es la misma. Un agente de Student Success puede resolver el 70% de las consultas operativas sin intervención humana (calendarios, materiales, certificados, pagos), y en los casos que escala deja un expediente completo para que el colega que toma la conversación no tenga que reconstruir el contexto desde cero.

El caso más instructivo para entender la lógica de fondo es el agente de mentores. Antes de cada sesión, cada mentor va a recibir un expediente de una página generado automáticamente: composición del grupo, conversaciones pendientes, señales de riesgo, hilo de objetivos de cada participante. El agente no actúa hacia los alumnos. Solo asegura que el mentor llegue con el contexto que hoy tarda horas en recopilar manualmente. El valor de un mentor de primer nivel aumenta en exacta proporción a la calidad del contexto que recibe.

---

**[INPUT SIMÓN BORRERO / INPUT RAPPI]**

---

Pedro Franceschi resolvió el reto de supervisar agentes en producción de una manera que habla bien de cómo piensan en Brex sobre los riesgos de escalar autonomía. Construyeron una capa que llaman Crab Trap: un proxy HTTP que intercepta todo el tráfico de sus agentes antes de que salga y lo pasa por otro modelo de inteligencia artificial que evalúa si la acción es coherente con el rol del agente. *"The best way to monitor what an agent is doing isn't to have a human looking at it. Is to actually have another LLM looking at it."* Y más específico todavía: *"It can go in and block that request at the network layer while the agent itself is not even aware that's happening."* Supervisar un agente a escala requiere otra inteligencia haciendo la revisión.

En 30X aplicamos una lógica parecida de otra forma: ningún agente pasa a producción sin siete días corriendo en paralelo al proceso humano, sin métricas positivas en su conjunto de escenarios de prueba, y sin un dueño explícito que responde por su comportamiento. La confianza en un agente se construye exactamente igual que la confianza en una persona nueva en el equipo: con evidencia acumulada, con supervisión gradualmente reducida a medida que el historial lo justifica, con claridad sobre quién responde cuando algo sale mal.

La transformación proceso a proceso no ocurre de golpe. Es un rediseño área por área de dónde pone su tiempo y su atención el equipo humano. Y en esa transición, lo que más subestiman las organizaciones al arrancar es que el cambio central es de criterio: saber exactamente qué tipo de trabajo le corresponde a cada uno.

---

**[INPUT SIMÓN BORRERO / INPUT RAPPI]**
