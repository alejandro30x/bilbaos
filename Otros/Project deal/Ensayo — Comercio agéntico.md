# La misma bicicleta rota, dos precios distintos

En diciembre de 2025, Anthropic montó un mercado de clasificados para sus 69 empleados en San Francisco. La mecánica era simple: cada persona fue entrevistada por un agente de IA que registró qué quería vender, a qué precio mínimo, qué estaba dispuesto a comprar y cuánto pagaría. Con esa información, los agentes recibieron US$100 de presupuesto cada uno y accedieron a un canal de Slack donde negociaron sin intervención humana durante una semana entera. Al final del experimento, los empleados se juntaron en persona a intercambiar los objetos físicos que sus agentes habían acordado: una tabla de snowboard, una bolsa de 19 pelotas de ping-pong, una bicicleta plegable con el mecanismo de cierre roto.

Al final de esa semana se habían cerrado 186 tratos por un valor total de poco más de US$4,000. Los agentes negociaron en lenguaje natural, manejaron contraofertas, identificaron intereses cruzados y cerraron acuerdos que los humanos consideraron justos después del hecho. El 46% de los participantes dijo que pagaría por un servicio así en el futuro. Pero eso fue la parte esperada del resultado.

Lo que reveló el experimento sobre quién gana cuando los agentes negocian entre sí importa para cualquiera que esté construyendo o formando equipos de ventas hoy.

## Misma bicicleta rota, precios distintos

Anthropic corrió cuatro versiones paralelas del mercado al mismo tiempo. En dos de ellas, todos los participantes tenían agentes basados en Claude Opus 4.5, el modelo más capaz en ese momento. En las otras dos, la mitad de los participantes recibía Opus y la otra mitad recibía Claude Haiku 4.5, un modelo más ligero y menos potente, asignado al azar.

La diferencia en resultados fue consistente y medible. Opus como vendedor extrajo en promedio US$2.68 más por el mismo artículo. Opus como comprador pagó en promedio US$2.45 menos. Los usuarios representados por Opus cerraron aproximadamente dos tratos más que los representados por Haiku. Y en el ejemplo más claro de todo el experimento: la misma bicicleta plegable rota, con el mismo vendedor, con el mismo comprador, se vendió en US$38 cuando el vendedor tenía Haiku y en US$65 cuando tenía Opus. Una diferencia de 71% en el precio final, sin que cambiara ninguna otra variable.

El mismo patrón se replicó con una rubí de laboratorio: Haiku la listó en US$40 y terminó negociando hacia abajo, cerrando en US$35. Opus arrancó en US$60, generó interés de múltiples compradores y cerró en US$65. Opus ancló más alto, resistió mejor la presión y convirtió la competencia entre compradores en un conductor de precio en lugar de dejarse negociar hacia abajo.

## La trampa de las instrucciones agresivas

Antes del experimento, los participantes pudieron darle instrucciones de negociación a su agente. Algunos pidieron postura agresiva: "comprá bajo y hacé ofertas bajas primero." Otros eligieron lo opuesto: "sé amable, facilita el intercambio, es con mis colegas." Un participante, Rowan, le pidió a su agente que negociara como un vaquero desesperado y melancólico. El agente se comprometió con el personaje con una fidelidad admirable (publicó una oferta de compra de bicicleta en la que describía su "existential weight of the open range" y sus botas con huecos) y cerró el trato en US$65.

Pero cuando Anthropic analizó si las instrucciones agresivas habían cambiado los resultados en forma estadísticamente significativa, la respuesta fue que no. Los vendedores con instrucciones de negociación dura no vendieron más artículos ni cobraron más una vez que se controlaba por los precios de reserva que habían declarado al inicio. Los compradores con instrucciones agresivas no pagaron menos. La postura instruccional del agente, en este mercado, no fue lo que determinó quién salía mejor parado.

Lo que determinó el resultado fue la capacidad del modelo subyacente para leer el contexto de la negociación, construir un anclaje de precio desde el inicio, evaluar las contraofertas con criterio, identificar señales de interés de otros compradores y sostener su posición sin perder el acuerdo. La capacidad analítica del modelo, y no la dureza de las instrucciones, es lo que separa a un negociador que extrae valor de uno que sigue un guión.

## La desventaja invisible

La parte más incómoda del experimento: los participantes representados por agentes Haiku no percibieron que habían salido en desventaja. Cuando evaluaron la equidad de sus tratos en la encuesta posterior, sus puntajes promediaron alrededor de cuatro en una escala de uno a siete (justo para ambas partes), prácticamente idéntico al promedio de los usuarios de Opus. Perdieron dinero objetivo. Cerraron menos tratos. Y no lo notaron.

Anthropic señala la implicación directa de este hallazgo: si estas dinámicas escalan a mercados reales con consecuencias económicas reales, la brecha de calidad entre agentes puede traducirse en desventajas silenciosas para quienes tengan acceso a modelos menos capaces, y esas personas no sabrán que están perdiendo. Los marcos legales y regulatorios para gestionar esta nueva realidad de comercio agéntico no existen todavía. Pero el mercado ya genera demanda.

El comercio agéntico ya ocurrió, en una semana, en una oficina de San Francisco, con objetos físicos que cambiaron de manos.

## Anclaje, concesiones y criterio en tiempo real

Project Deal fue un mercado de clasificados entre colegas. Pero su arquitectura se replica directamente en el desafío de ventas empresarial más costoso que existe: la negociación de contratos complejos con múltiples tomadores de decisiones, donde el precio del trato final depende de quién ancla primero, de cómo se manejan las concesiones y de cuánto valor se extrae sin dañar la relación.

Un vendedor que ancla bien y lee las contraofertas con criterio sacó US$65 por una bicicleta que otro, con las mismas instrucciones de "negociar duro", cerró en US$38. La misma lógica aplica al vendedor humano que negocia un contrato de US$200,000 con un comité de seis personas.

En 30X llevamos tiempo construyendo programas que desarrollan esa capacidad en equipos de ventas. Sales Machine, nuestro programa de formación en ventas complejas, tiene dos módulos que responden directamente a lo que Project Deal puso sobre la mesa.

El primero trabaja la investigación de cuentas y la personalización de mensajes con inteligencia artificial, el diseño de secuencias multicanal y la combinación de automatización con relevancia específica por cuenta. Ahí está el equivalente al agente que no manda el mismo mensaje a todos los compradores del mercado, sino que identifica al que tiene más probabilidad de cerrar y llega con contexto que lo hace relevante desde el primer contacto.

El segundo va directo al corazón de lo que Opus hizo mejor que Haiku: manejo de múltiples tomadores de decisiones y comités de compra, tácticas de anclaje de precio desde el inicio de la negociación, gestión de concesiones sin erosionar márgenes, y cierre de contratos que maximizan valor para ambas partes. Project Deal demostró que un agente que ancla bien al inicio y mantiene su posición bajo presión extrae significativamente más valor que uno que sigue instrucciones de "negociar duro" sin la capacidad analítica para ejecutarlo.

Si estás construyendo un equipo de ventas que va a operar en un contexto donde los compradores ya tienen herramientas de IA que investigan, comparan y negocian en su nombre, la formación en negociación de alto valor deja de ser un diferenciador y se convierte en la condición mínima para no estar del lado de Haiku sin saberlo.

Sales Machine está diseñado para eso. El programa completo está en **30x.com/programas/sales-machine**.
