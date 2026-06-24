# **Estrategia 30X Agent-First — Hoja de ruta hacia una compañía orientada a agentes**

Documento de estrategia integral (visión ejecutiva \+ roadmap operativo) para transformar 30X en una compañía agent-first, apalancada en la infraestructura de [**Proyecto Oráculo**](https://www.notion.so/Proyecto-Or-culo-33e4cb3336978116b259f5601426581c?pvs=21) y las [**Definiciones de Arquitectura 30X (Data \+ Agentes)**](https://www.notion.so/8-Definiciones-de-Arquitectura-30X-Data-Agentes-3424cb33369781029355fbd3a54e7771?pvs=21).

**Audiencia:** Founders, equipo ejecutivo, owners de producto/data/comercial/community.

**Horizonte:** 18 meses (Q2 2026 – Q3 2027), con hitos trimestrales.

**Versión:** 1.0 — Abril 2026\.

---

## **0\. TL;DR**

30X tiene una ventaja única en LATAM: cohortes presenciales inmersivas, \+2.000 alumni, mentores fundadores y una operación con datos ricos y conversacionales. La oportunidad es convertir esa operación en la **primera escuela ejecutiva agent-first de LATAM**, donde cada interacción con alumno, lead, mentor o empresa cliente está mediada — o asistida — por un agente especializado, anclado a un perfil 360° construido por Oráculo.

La estrategia se sostiene en cuatro apuestas:

1. **Producto:** evolucionar de "escuela con LMS" a **plataforma de agentes** sobre la red 30X (6 agentes en producción \+ extensiones B2B).  
2. **Organización:** instalar el rol de *Agent Owner* por dominio, formar un *Agent Operations* central y elevar la fluidez con IA de todo el equipo.  
3. **Procesos:** reescribir los workflows de cada área (Ventas, Comunidad, Cohort Ops, Mentores, Marketing, Finanzas) con un agente como copiloto o ejecutor por defecto.  
4. **Go-to-market:** monetizar la capacidad agent-first como (a) mejor experiencia de alumno, (b) producto B2B "30X Agents for Companies" y (c) servicios de implementación.

**Apuesta financiera:** invertir \~USD 1,2–1,8M en 18 meses (talento, infraestructura GCP, modelos), con retorno esperado vía: \+20pp de tasa de conversión lead→enrollment, –35% de costo de soporte por alumno, \+15% NPS, y un nuevo revenue stream B2B con ARR proyectado USD 1,5M al cierre del Año 2\.

---

## **1\. Por qué agent-first, por qué ahora**

### **1.1 El contexto**

30X opera en una categoría — educación ejecutiva LATAM — donde la diferenciación no se gana con contenido (todos tienen contenido), sino con **experiencia**, **comunidad** y **outcomes profesionales**. Los tres dependen críticamente de la calidad y velocidad de cada interacción humana: el lead que pregunta a las 11pm, el alumno que se atrasó dos sesiones, el mentor que llega a una sesión sin contexto del grupo, la empresa B2B que compara propuestas.

Esas interacciones hoy se atienden bien, pero **no escalan linealmente**: doblar alumnos requiere \~doblar headcount de Student Success, Community Managers y SDRs. Los agentes rompen esa ecuación.

### **1.2 Por qué *ahora***

* **Capacidades técnicas listas:** modelos con calidad consistente para tareas de soporte, calificación y resumen; tooling de orquestación (LangGraph, MCP) maduro; GCP con stack agentic completo (Vertex AI Agent Builder, Vector Search).  
* **Activos de 30X listos:** Oráculo provee el **perfil 360°** y el **data lake** que dan a los agentes contexto real — sin esto, los agentes son chatbots genéricos.  
* **Ventana competitiva:** ningún competidor regional opera todavía una red multi-agente con datos propios. La ventaja se cierra en 18–24 meses.

### **1.3 Qué significa "agent-first" para 30X**

No significa reemplazar humanos. Significa que en cada proceso operativo y de cara al cliente la pregunta de diseño cambia de "¿qué humano hace esto?" a **"¿qué agente lo intenta primero, con qué tools, y cuándo escala a humano?"**.

Es un cambio de *default*: el humano ya no es la primera línea, es la línea de juicio, vínculo y decisión sensible.

---

## **2\. Visión y principios rectores**

### **2.1 Visión 18 meses**

**"En Q3 2027, todo lead, alumno, mentor y cliente B2B de 30X interactúa con — o es asistido por — al menos un agente especializado de la Red 30X, anclado a un perfil 360° vivo, en cualquier canal y en menos de 60 segundos."**

### **2.2 Principios rectores (no negociables)**

Estos principios se heredan de [§2 de la Arquitectura general 8.4](https://www.notion.so/8-4-Sistema-multi-agente-Arquitectura-general-3424cb333697810188cae6fc8573b660?pvs=21) y se elevan a principios de empresa:

1. **Agente \= rol acotado, no asistente genérico.** Un agente, un *job-to-be-done*, tools mínimas. Si crece, se divide.  
2. **Human-in-the-loop por defecto** para acciones con efecto externo (mensajes salientes, movimientos en CRM, descuentos, compromisos contractuales).  
3. **Observabilidad antes que autonomía.** Un agente no gana autonomía hasta que tiene métricas verdes ≥ 7 días en shadow.  
4. **Citas obligatorias.** Toda afirmación factual del agente referencia a un `message_id`, fila del warehouse o documento del playbook 30X.  
5. **Privacidad y consentimiento desde el día 1** — derecho al olvido cubre también memoria episódica de agentes.  
6. **Modelo agnóstico.** Toda la arquitectura razona en *capability tiers* (fast / balanced / reasoning), no en proveedores. Cambiar de Claude a GPT a Gemini no requiere reescribir agentes.

---

## **3\. Pilares estratégicos**

La transformación se ejecuta a lo largo de cuatro pilares sincronizados. Ninguno funciona aislado: producto sin organización fracasa en adopción; procesos sin go-to-market no se monetizan.

### **3.1 Pilar 1 — Producto y Agentes**

**Tesis:** la Red 30X (6 agentes definidos en [§8.6](https://www.notion.so/8-6-Sistema-multi-agente-Agentes-3424cb33369781578d70d280ec331829?pvs=21)) es el producto. Todo lo demás (LMS, CRM, Circle, WhatsApp) son canales o sistemas de soporte.

#### **Catálogo de agentes priorizado**

Los 6 agentes ya definidos en arquitectura, ordenados por secuencia de implementación según riesgo × valor:

| Orden | Agente | Modo | Por qué este orden | Owner |
| ----- | ----- | ----- | ----- | ----- |
| 1 | **Mentor Insights** | human-facing read-only | Bajo riesgo (no actúa hacia afuera), valor perceptivo alto, prueba el stack | Producto \+ Mentores |
| 2 | **Analytics** | human-facing on-demand | Sustituye 60% de pedidos a Data, libera al equipo, prueba RAG sobre warehouse | Data / Founders |
| 3 | **Student Success** | user-facing | Mayor volumen de tickets, ROI inmediato en costo de soporte | Student Ops |
| 4 | **Sales Qualification** | user-facing | Impacto directo en revenue (conversión lead→enrollment) | Comercial |
| 5 | **Cohort Ops** | autónomo batch | Detecta riesgos de cohorte (asistencia, NPS) antes de que escalen | Cohort Ops |
| 6 | **Community** | autónomo batch | Reactivación de alumni, matching, digest semanal Circle | Community |

**Extensiones más allá de los 6 base** (Año 2):

* **Mentor Matchmaker** — sugiere mentor óptimo por sesión según topic \+ perfil de cohorte.  
* **B2B Account Agent** — opera cuentas corporativas (renovaciones, ampliaciones de seats, NPS B2B).  
* **Curriculum Agent** — analiza outcomes y propone ajustes al programa.  
* **Alumni Career Agent** — para alumni: detecta cambios de rol, propone networking dentro de la red.

#### **Roadmap de producto (hitos trimestrales)**

* **Q2 2026 (M0–M3) — Foundation.** Mentor Insights en producción para 100% de mentores. Oráculo v1 (perfiles 360° \+ vector DB) operativo. Catálogo de tools v1 ([§8.5](https://www.notion.so/8-5-Sistema-multi-agente-Cat-logo-de-tools-3424cb33369781f2bc00d9a35929725d?pvs=21)) deployado.  
* **Q3 2026 (M4–M6) — Internal scale.** Analytics agent abierto a todo staff. Student Success en piloto cerrado (1 cohorte). Loop de evaluación ([§8.7](https://www.notion.so/8-7-Sistema-multi-agente-Loop-de-evaluaci-n-3424cb33369781c29bd0e4117994a9aa?pvs=21)) con golden sets de 50 escenarios por agente.  
* **Q4 2026 (M7–M9) — User-facing rollout.** Student Success en producción para todas las cohortes activas. Sales Qualification en piloto. Cohort Ops corriendo en shadow.  
* **Q1 2027 (M10–M12) — Full network.** 6 agentes en producción. Community Agent en operación. Métricas de éxito por agente publicadas mensualmente.  
* **Q2 2027 (M13–M15) — B2B agents.** Lanzamiento de "30X Agents for Companies" (ver §3.4). Account Agent y Mentor Matchmaker.  
* **Q3 2027 (M16–M18) — Platform.** Marketplace interno de tools y agentes; primeros agentes co-construidos con clientes B2B.

#### **Experiencia de usuario**

* **Alumno:** un único punto de entrada conversacional (WhatsApp \+ web) con identidad continua entre canales. El agente lo conoce desde el primer mensaje (rol, cohorte, sesiones, mentores asignados).  
* **Mentor:** cada sesión arranca con un *dossier* de 1 página generado por Mentor Insights (composición de cohorte, hilos pendientes, casos en marcha).  
* **Staff:** un "Agent Console" donde cada miembro ve la cola de aprobaciones humanas que le corresponde, con contexto pre-cargado.  
* **Cliente B2B:** dashboard con agente conversacional sobre los datos de su programa (engagement, outcomes, ROI proxy).

### **3.2 Pilar 2 — Organización y Talento**

**Tesis:** una empresa agent-first no se construye con la estructura de una empresa SaaS tradicional. Necesita roles nuevos, alfabetización de IA en todos los equipos y un grupo central que tenga la *propiedad* de la red de agentes.

#### **Nuevos roles (Año 1\)**

| Rol | Headcount | Misión | Reporta a |
| ----- | ----- | ----- | ----- |
| **Head of Agent Operations** | 1 | Dueño de la Red 30X end-to-end. Define roadmap, prioridades, gates de calidad. | CEO / CTO |
| **Agent Owner** (uno por dominio) | 4–6 | Dueño del agente: prompts, tools, evals, métricas. Trabaja embebido en su área (Comercial, Student Ops, Community, etc.). | Head of Agent Ops |
| **Prompt & Eval Engineer** | 2 | Mantiene golden sets, rúbricas, datasets de regresión, herramientas de eval. | Head of Agent Ops |
| **Agent SRE** | 1 | Observabilidad, costos, latencia, rate limits, secret hygiene, on-call de agentes. | Head of Engineering |
| **Data / Knowledge Engineer** | 2 | Mantiene Snowflake/BigQuery, vector DB, freshness de playbooks, retention. | Head of Data |
| **Trust & Safety Lead** (parcial) | 0,5 FTE | Policies, compliance, derecho al olvido, incidentes. | COO |

#### **Roles existentes que cambian de naturaleza**

* **Student Success Manager** → de "primera línea de soporte" a *escalation handler \+ curador de playbooks* del agente.  
* **SDR / BDR** → de "calificar leads desde cero" a *cierre y conversación humana de leads pre-calificados*.  
* **Community Manager** → de "crear contenido manualmente" a *editor de digests y matches propuestos por agente*.  
* **Mentor** → no cambia su rol pedagógico, gana un copiloto (Mentor Insights) y aporta feedback estructurado al agente.

#### **Alfabetización agent-first del equipo**

* **Mes 1–3:** taller obligatorio para todo el equipo ("How agents work, how to brief them, how to review their output"). Certificación interna.  
* **Mes 4–6:** cada equipo identifica 3 procesos suyos para *agentificar*. Quincena de "agent sprints" trimestrales.  
* **Mes 7–18:** evaluación de desempeño individual incorpora dimensión "colaboración con agentes" (uso, calidad de feedback al agente, mejoras propuestas).

#### **Cultura**

* **Default agent-first en diseño de procesos:** todo nuevo proceso pasa por la pregunta "¿qué agente lo hace?". Si la respuesta es "ninguno", se justifica.  
* **Bug bashes de agentes:** mensual, todo el equipo prueba un agente y registra fallas.  
* **Agent Sunset Reviews:** trimestral, se revisan agentes con bajo uso o ROI negativo y se deprecan sin culpa.

### **3.3 Pilar 3 — Procesos internos agent-first**

**Tesis:** la transformación se gana o se pierde en la operación diaria. Cada área tiene un "flujo agentificado" objetivo y métricas de adopción.

A continuación, el rediseño objetivo por área, con el agente que la sostiene y el cambio de comportamiento esperado.

#### **3.3.1 Comercial / Ventas**

* **Antes:** SDR califica todo lead manualmente; respuestas en horario laboral; CRM se actualiza con lag.  
* **Después:** **Sales Qualification Agent** responde el primer mensaje en \< 60s por WhatsApp/email/web, califica con framework BANT-T (con T de track de interés), agenda llamada con Account Executive si pasa el umbral, y propone update de deal en CRM (con aprobación humana).  
* **Métricas de adopción:** 90% de leads tocados por agente antes que humano; tiempo de primera respuesta p95 \< 90s; conversión lead→enrollment \+20pp en 12 meses.

#### **3.3.2 Student Success / Soporte**

* **Antes:** tickets manuales por WhatsApp/Slack/email; respuestas inconsistentes; SLA difícil de sostener fuera de horario.  
* **Después:** **Student Success Agent** atiende 24/7, resuelve consultas operativas (calendarios, materiales, certificados, pagos), escala con handoff packet ([§8.4 §5.3](https://www.notion.so/8-4-Sistema-multi-agente-Arquitectura-general-3424cb333697810188cae6fc8573b660?pvs=21)) cuando la consulta requiere juicio o vínculo.  
* **Métricas:** 70% de consultas resueltas sin humano; CSAT del agente ≥ 4.4/5; tiempo de primera respuesta p95 \< 30s.

#### **3.3.3 Cohort Operations**

* **Antes:** seguimiento manual de asistencia, NPS, alertas tardías de riesgo de cohorte.  
* **Después:** **Cohort Ops Agent** corre cada noche, detecta señales (asistencia caída, NPS bajo, mensajes negativos en grupo), propone acciones (llamada del director académico, ajuste de mentor, mensaje personalizado), espera aprobación.  
* **Métricas:** detección de cohortes en riesgo ≥ 5 días antes que el método actual; 100% de propuestas con evidencia citada; reducción de churn intra-cohorte 30%.

#### **3.3.4 Mentores**

* **Antes:** mentor llega a la sesión con info dispersa; baja personalización al grupo.  
* **Después:** **Mentor Insights Agent** entrega dossier 24h antes (composición, casos pendientes, hilos abiertos, sensibilidades). Read-only, no actúa hacia el alumno.  
* **Métricas:** 100% de sesiones con dossier; NPS de mentor → cohorte \+0,5 puntos; menor tiempo de prep mentor.

#### **3.3.5 Comunidad ([Circle.so](http://Circle.so) \+ alumni)**

* **Antes:** digest semanal manual; matching alumno-alumno casi nulo; reenganche de alumni esporádico.  
* **Después:** **Community Agent** corre semanal, propone digest, sugiere matches profesionales, identifica alumni a reactivar (cambio de rol detectado, nuevo funding, etc.).  
* **Métricas:** engagement Circle \+30%; \#matches alumni→alumni aceptados/mes; \#alumni reactivados/mes.

#### **3.3.6 Marketing**

* **Antes:** segmentación gruesa, campañas "a todos", attribution estimada.  
* **Después:** copys, segmentos y emails generados sobre el perfil 360° de Oráculo. Agente propuesto como Año 2 (Marketing Agent, no incluido en los 6 base).  
* **Métricas:** CPL por canal \-20%; CTR de campañas segmentadas 2x.

#### **3.3.7 Finanzas y operación interna**

* **Antes:** reportes mensuales manuales sobre Stripe/Mercado Pago/Hubspot; reconciliación lenta.  
* **Después:** **Analytics Agent** responde Q\&A sobre warehouse en lenguaje natural (CAC, fill rate, margen por cohorte). Reconciliación financiera asistida por agente con aprobación humana.  
* **Métricas:** 60% de reportes ad-hoc resueltos por agente sin involucrar a Data; cierre mensual –3 días.

### **3.4 Pilar 4 — Go-to-market y monetización**

**Tesis:** la capacidad agent-first se traduce en (a) mejor producto core (B2C/individual), (b) un nuevo producto B2B y (c) servicios profesionales. Las tres líneas se refuerzan: el B2B financia la plataforma, los servicios validan los agentes en clientes reales, y el core mantiene el flywheel de datos.

#### **3.4.1 Línea 1 — Mejor experiencia core (defensiva, retención)**

El impacto de los agentes en la experiencia core se *narra* sin necesidad de monetizar directamente:

* *"Tu cohorte está acompañada por la Red 30X: un equipo de agentes que conoce tu perfil, tu objetivo y tu progreso"* — claim de marketing.  
* Mejora medible en NPS, tasa de finalización y tasa de re-inscripción.  
* Defensa contra entrantes con LLMs genéricos: nuestros agentes están anclados a *nuestros* datos y *nuestros* mentores.

#### **3.4.2 Línea 2 — "30X Agents for Companies" (ofensiva, nuevo revenue)**

**Producto:** licencia anual a empresas que ya compran programas B2B de 30X, dándoles acceso a agentes propios entrenados con sus playbooks y conectados a sus datos:

* **Talent Development Agent:** identifica gaps de capacitación en sus equipos cruzando perfil con outcomes 30X.  
* **Mentor-on-Demand Agent:** versión empresa del Student Success Agent, contestando dudas de su equipo sobre frameworks 30X.  
* **Cohort B2B Operations Agent:** opera cohortes in-company.

**Modelo comercial:**

* Pricing por seats activos \+ fee de implementación.  
* Tiers: Starter (hasta 50 seats), Growth (51–200), Enterprise (\>200, con agentes custom).  
* ARPU objetivo Starter: USD 18k/año; Growth: USD 60k/año; Enterprise: USD 150k+/año.

**Proyección conservadora:**

* Q2 2027 (lanzamiento): 5 cuentas Starter \+ 2 Growth → \~USD 210k ARR.  
* Q4 2027: 15 Starter \+ 6 Growth \+ 1 Enterprise → \~USD 780k ARR.  
* Q4 2028 (extrapolado fuera de scope de este doc): \~USD 2,5M ARR.

#### **3.4.3 Línea 3 — Servicios profesionales (puente)**

Mientras la línea 2 madura, ofrecer **"Agent Implementation Services"** a 5–8 cuentas selectas: implementar agentes propios del cliente con metodología 30X. Pricing por proyecto USD 80–250k. Doble propósito: revenue temprano \+ aprendizaje real para perfeccionar el producto.

#### **3.4.4 Posicionamiento y mensaje**

* **Frase posicionamiento:** *"30X — La escuela ejecutiva LATAM con su propia red de agentes."*  
* **Diferenciadores defendibles:** (1) datos propios de cohortes y mentores; (2) red de mentores fundadores; (3) operación presencial que genera *ground truth* difícil de replicar; (4) agentes especializados, no chatbot genérico.  
* **Anti-posicionamiento:** no somos "AI tutoring", no somos "un GPT para empresas", no reemplazamos al mentor.

---

## **4\. Arquitectura habilitante**

La estrategia se sostiene sobre la arquitectura definida en Proyecto Oráculo. Esta sección la resume desde la lente estratégica, enlazando a los documentos canónicos.

### **4.1 Capas**

1. **Datos estructurados** — Snowflake/BigQuery según [§8.1](https://www.notion.so/8-1-Modelo-de-datos-Snowflake-3424cb33369781699f4bdc87d8b2fd23?pvs=21): hechos (enrollments, payments, lead pipeline, attendance, community engagement) y dimensiones jerarquizadas. Es el *ground truth* numérico de los agentes.  
2. **Datos no estructurados** — Vector DB ([§8.2](https://www.notion.so/8-2-Modelo-de-conversaciones-no-estructuradas-Vector-DB-3424cb33369781ff905bc45111029b23?pvs=21)): conversaciones (WhatsApp, Slack, email), playbooks, transcripciones de sesiones. Es el *ground truth* lingüístico.  
3. **Capa de tools compartidas** — Catálogo de [§8.5](https://www.notion.so/8-5-Sistema-multi-agente-Cat-logo-de-tools-3424cb33369781f2bc00d9a35929725d?pvs=21): 15 tools con contratos JSON Schema (retrieval, warehouse, memoria, acciones operativas, human-in-the-loop).  
4. **Red de agentes** — 6 agentes definidos ([§8.6](https://www.notion.so/8-6-Sistema-multi-agente-Agentes-3424cb33369781578d70d280ec331829?pvs=21)) más extensiones. Cada agente cumple el contrato universal ([§8.4](https://www.notion.so/8-4-Sistema-multi-agente-Arquitectura-general-3424cb333697810188cae6fc8573b660?pvs=21)).  
5. **Loop de evaluación** — 4 niveles ([§8.7](https://www.notion.so/8-7-Sistema-multi-agente-Loop-de-evaluaci-n-3424cb33369781c29bd0e4117994a9aa?pvs=21)): unit, component, end-to-end, human-in-the-loop. Gate de promoción a producción.  
6. **Observabilidad** — eventos estructurados (`run.started`, `tool.called`, `policy.triggered`, `handoff.emitted`), KPIs operativos, dashboards.

### **4.2 Decisiones arquitectónicas críticas (a cerrar Q2 2026\)**

Heredadas de [§8.4 §11](https://www.notion.so/8-4-Sistema-multi-agente-Arquitectura-general-3424cb333697810188cae6fc8573b660?pvs=21):

* Orquestador: workflow engine determinista (Cloud Workflows / Temporal) — *propuesta validada en este documento*.  
* Topología MCP: un servidor por dominio (conversations, crm, warehouse) — *validada*.  
* Memoria episódica: compartida entre agentes user-facing con ACL por `student_id` — *validada*.  
* Cola de aprobación humana: canal Slack dedicado \+ dashboard propio — *validada*.

---

## **5\. Gobernanza, riesgo y compliance**

### **5.1 Gobernanza**

* **Agent Council:** comité quincenal (Head of Agent Ops \+ Agent Owners \+ Trust & Safety \+ 1 representante de cada área que consume agentes). Revisa métricas, incidentes, propuestas de cambio.  
* **Promote-to-prod gate:** ningún agente pasa a producción sin (1) eval suite verde, (2) shadow ≥ 7 días, (3) owner definido, (4) runbook de rollback, (5) policies declaradas y testeadas. Heredado de [§10 de la Arquitectura](https://www.notion.so/8-4-Sistema-multi-agente-Arquitectura-general-3424cb333697810188cae6fc8573b660?pvs=21).  
* **Sunset:** agentes con uso \< umbral o ROI negativo se deprecan en review trimestral.

### **5.2 Riesgos top y mitigaciones**

| Riesgo | Severidad | Mitigación |
| ----- | ----- | ----- |
| Agente promete algo no autorizado (precio, fecha) | Alta | Policy `no_commitments` • clasificador \+ human-in-the-loop para cualquier mensaje saliente con compromisos |
| Prompt injection desde mensaje de usuario | Alta | Inputs marcados como *untrusted*, defensa en sistema, eval específica de inyección |
| Datos sensibles filtrados en respuestas | Crítica | ACL por request, validador de output, redacción automática, retention policy |
| Sobre-dependencia de un proveedor LLM | Media | Capability tier abstracto; mantener 2 proveedores activos al menos |
| Resistencia interna del equipo | Media | Plan de gestión del cambio (ver §6.4); roles nuevos creados antes de pedir cambios de comportamiento |
| Baja adopción de mentores al dossier | Media | Co-diseño con 5 mentores piloto antes del rollout; iteración basada en feedback |
| Escalada de costos de inferencia | Media | Tiering (fast/balanced/reasoning); presupuestos por agente; alertas a 80% |
| Incidente público con un agente | Alta | Plan de respuesta a incidentes; capacidad de rollback en \< 5 min; playbook de comunicación externa |

### **5.3 Compliance y privacidad**

* Consentimiento informado de alumnos al ingreso: el procesamiento conversacional con agentes y la construcción del perfil 360° son parte de los términos.  
* Derecho al olvido cubre `agent_sessions` y memoria episódica.  
* Logs (`LOG.AGENT_RUNS`, `LOG.TOOL_CALLS`) con 2 años de retención y acceso restringido.  
* Para B2B: contratos con DPA explícito sobre uso de datos del cliente, aislamiento por tenant, opción de modelo on-VPC para Enterprise.

---

## **6\. Plan de ejecución 18 meses**

### **6.1 Roadmap consolidado por trimestre**

| Trimestre | Producto | Organización | Procesos | GTM |
| ----- | ----- | ----- | ----- | ----- |
| **Q2 2026** | Mentor Insights GA; tools v1; Oráculo v1 | Hire Head of Agent Ops \+ 2 Agent Owners \+ 1 Eval Eng | Workflow mentor agent-asistido | Definir pricing y narrativa B2B |
| **Q3 2026** | Analytics GA interno; Student Success piloto | Onboarding del equipo; primer Agent Sprint | Workflow Analytics agent-first | 2 servicios profesionales piloto |
| **Q4 2026** | Student Success GA; Sales Qualification piloto; Cohort Ops shadow | \+1 Agent Owner \+ 1 SRE | Workflow ventas agent-first | 3 servicios profesionales |
| **Q1 2027** | Sales Qualification GA; Cohort Ops GA; Community piloto | Evaluación con dimensión "colaboración con agentes" | Workflows de community y cohort ops agent-first | Anuncio público B2B |
| **Q2 2027** | Community GA; B2B agents (Account, Mentor Matchmaker) | \+2 hires Comercial B2B | Procesos B2B agent-first | Lanzamiento "30X Agents for Companies" |
| **Q3 2027** | Marketplace de agentes/tools; Curriculum \+ Career agents | Estructura definitiva agent-first | Reorg formal por dominios agent-owned | 15+ cuentas B2B activas |

### **6.2 OKRs**

#### **Año 1 (Q2 2026 – Q1 2027\)**

* **O1: La Red 30X opera con calidad consistente.**  
  * KR1: 6 agentes en producción al cierre de Q1 2027\.  
  * KR2: cada agente con eval suite verde ≥ 90% en su golden set.  
  * KR3: 0 incidentes críticos abiertos \> 24h.  
* **O2: Los agentes generan impacto medible en el core business.**  
  * KR1: Tiempo de primera respuesta p95 (Student Success) \< 30s.  
  * KR2: Conversión lead→enrollment \+15pp YoY.  
  * KR3: NPS de cohorte \+10% YoY.  
  * KR4: Costo de soporte por alumno –30% YoY.  
* **O3: El equipo opera agent-first.**  
  * KR1: 100% del staff completó certificación interna.  
  * KR2: Cada área identificó y agentificó ≥ 3 procesos.  
  * KR3: 80% de tickets internos pasan primero por un agente.

#### **Año 2 (Q2 2027 – Q3 2027, primeros 6 meses)**

* **O4: Línea B2B "30X Agents for Companies" tracciona.**  
  * KR1: 15+ cuentas activas, ARR ≥ USD 1,5M al cierre de Q3 2027\.  
  * KR2: NPS B2B ≥ 50\.  
  * KR3: 3 agentes co-construidos con clientes en producción.  
* **O5: 30X es referente regional en agent-first.**  
  * KR1: 3 publicaciones técnicas (blog/talk) sobre la Red 30X.  
  * KR2: 2 partnerships estratégicos (cloud, modelo, ecosistema).

### **6.3 Inversión estimada (18 meses)**

| Categoría | USD | Notas |
| ----- | ----- | ----- |
| Talento (10 hires nuevos \+ retención) | 850k | Head of Agent Ops, Agent Owners, Eval Eng, SRE, Data Eng, T\&S, Comercial B2B |
| Infraestructura GCP (compute, storage, vector, observabilidad) | 180k | Crece con tráfico; estimado conservador |
| Modelos (inferencia LLM tier mix) | 220k | Tiering agresivo; supuesto 30% reasoning, 50% balanced, 20% fast |
| Tooling (eval, observability, security) | 60k | Combinación open source \+ SaaS |
| Implementación inicial B2B (PS) | 80k | Pre-venta, demos, pilots |
| **Total** | **\~USD 1,39M** | Rango: 1,2M–1,8M según ritmo |

### **6.4 Gestión del cambio**

* **Comunicación interna:** all-hands mensual con métricas de la Red 30X; dashboard público interno.  
* **Programa de embajadores:** 1 embajador por equipo, capacitado primero, ayuda a su área.  
* **Reconocimiento:** premio trimestral al "mejor uso colaborativo de un agente".  
* **Honestidad sobre fallos:** post-mortems públicos internos de incidentes de agentes; cero blame.

---

## **7\. Métricas y dashboard ejecutivo**

Un dashboard único, revisado semanal por el Agent Council y mensual por el equipo ejecutivo.

### **7.1 Métricas de plataforma**

* 

```
# agentes en producción / shadow / dev.
```

* Tasa de éxito por agente (ok / error / escalated).  
* p50 / p95 latencia por agente.  
* Costo USD por run y por resolución.  
* % de runs con policy activada.  
* % de aprobaciones humanas aceptadas.

### **7.2 Métricas de negocio influidas por agentes**

* Tiempo de primera respuesta por canal.  
* Conversión lead→enrollment.  
* NPS de cohorte / mentor / B2B.  
* CSAT por agente user-facing.  
* Cost-to-serve por alumno.  
* ARR B2B y \# cuentas activas.

### **7.3 Métricas de organización**

* 

```
# procesos agentificados por área.
```

* % staff certificado.  
* 

```
# mejoras propuestas al agente por mes (señal de cultura).
```

---

## **8\. Hitos no negociables (fechas duras)**

* **30 jun 2026:** Mentor Insights en producción para 100% de mentores.  
* **30 sep 2026:** Analytics Agent abierto a todo staff; 50% del staff certificado.  
* **31 dic 2026:** Student Success en producción para todas las cohortes activas.  
* **31 mar 2027:** 6 agentes core en producción; Año 1 OKRs cerrados.  
* **30 jun 2027:** Lanzamiento público de "30X Agents for Companies" con 5 cuentas en pipeline.  
* **30 sep 2027:** ARR B2B ≥ USD 1,5M; reorg agent-first formal.

---

## **9\. Próximos pasos inmediatos (próximos 30 días)**

1. **Aprobación ejecutiva** de esta estrategia (Founders \+ CTO \+ COO).  
2. **Apertura de 3 búsquedas:** Head of Agent Ops, Agent Owner (Student Success), Eval Engineer.  
3. **Cerrar las 4 decisiones abiertas** de [§8.4 §11](https://www.notion.so/8-4-Sistema-multi-agente-Arquitectura-general-3424cb333697810188cae6fc8573b660?pvs=21) en un workshop de medio día.  
4. **Construir golden set de Mentor Insights** (50 escenarios) con 5 mentores piloto.  
5. **Comunicación interna** del cambio: all-hands con la visión y el roadmap de los primeros 6 meses.  
6. **Preparar narrativa B2B** (deck \+ pricing draft) para validar con 3 clientes corporativos actuales antes de Q4 2026\.

---

## **10\. Anexos y referencias**

* 🔮 [**Proyecto Oráculo (raíz)**](https://www.notion.so/Proyecto-Or-culo-33e4cb3336978116b259f5601426581c?pvs=21) — visión, stack, principios.  
* 🧩 [**8\. Definiciones de Arquitectura 30X (Data \+ Agentes)**](https://www.notion.so/8-Definiciones-de-Arquitectura-30X-Data-Agentes-3424cb33369781029355fbd3a54e7771?pvs=21) — paquete completo.  
* ❄️ [**8.1 Modelo de datos Snowflake**](https://www.notion.so/8-1-Modelo-de-datos-Snowflake-3424cb33369781699f4bdc87d8b2fd23?pvs=21).  
* [**8.2 Modelo de conversaciones no estructuradas (Vector DB)**](https://www.notion.so/8-2-Modelo-de-conversaciones-no-estructuradas-Vector-DB-3424cb33369781ff905bc45111029b23?pvs=21).  
* 🧭 [**8.3 Sistema multi-agente — Índice**](https://www.notion.so/8-3-Sistema-multi-agente-ndice-3424cb333697811a8361d77b47d25855?pvs=21).  
* 🏛️ [**8.4 Arquitectura general del sistema multi-agente**](https://www.notion.so/8-4-Sistema-multi-agente-Arquitectura-general-3424cb333697810188cae6fc8573b660?pvs=21) — contrato universal, policies, observabilidad.  
* [**8.5 Catálogo de tools**](https://www.notion.so/8-5-Sistema-multi-agente-Cat-logo-de-tools-3424cb33369781f2bc00d9a35929725d?pvs=21).  
* 🤖 [**8.6 Agentes (fichas)**](https://www.notion.so/8-6-Sistema-multi-agente-Agentes-3424cb33369781578d70d280ec331829?pvs=21) — los 6 agentes base.  
* [**8.7 Loop de evaluación**](https://www.notion.so/8-7-Sistema-multi-agente-Loop-de-evaluaci-n-3424cb33369781c29bd0e4117994a9aa?pvs=21).  
* 🤖 [**4\. Red de Agentes Inteligentes (30X) — implementación de referencia**](https://www.notion.so/4-Red-de-Agentes-Inteligentes-30X-33e4cb333697815cb741f8fc6e0c3de7?pvs=21).

---

*Documento vivo. Próxima revisión programada: cierre de Q2 2026\.*

[Anexo A — Infraestructura de agentes (capas y stack GCP)](https://www.notion.so/Anexo-A-Infraestructura-de-agentes-capas-y-stack-GCP-34e4cb33369781b7a3cff99afdfcf506?pvs=21)

[OK de los founders — Apuesta agent-first](https://www.notion.so/OK-de-los-founders-Apuesta-agent-first-34e4cb33369781b4bb14f4da83591ae1?pvs=21)

[Mentor Insights v0 — spec ejecutable \+ golden set](https://www.notion.so/Mentor-Insights-v0-spec-ejecutable-golden-set-34e4cb3336978196a2a8ca3d5f69a340?pvs=21)

