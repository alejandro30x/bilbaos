# Pedro Francesci \- BREX

### **1\. La visión sobre los "Empleados Virtuales"**

Franceschi expresa un profundo interés en crear entidades de IA que se integren a la empresa de la misma forma que un humano.

"I am really interested in this idea of virtual employees. So how do you actually deploy virtual employees inside a company that look and feel and act like an employee? So they are real people with real names on slack on email engaging with people joining meetings."

### **2\. El caso de "Jim": El reclutador autónomo que crea sus propias habilidades**

En Brex, utilizaron OpenClaw para crear un agente de reclutamiento llamado Jim. Lo más destacado para Franceschi no es solo que interactúe, sino su capacidad para generar nuevas funciones sin necesidad de código (self-bootstrap).

"...we're experimenting in Ibrex is actually using openclaw to create virtual employees. So we created this virtual recruiter, for example. We call him Jim. And Jim is literally a slack entity, a slack person. Has his own email and engages and talks to recruiters internally."

"And the whole challenge was, how do you build Jim without writing a single line of code?"

"And the really interesting thing is you see a recruiter engage in your gym and then saying... look, can I take a look at this person's application? I have a sense that this resume was fabricated. So how do you look at that? And then the agent looked at that and actually built a capability of screening a resume and understanding if it was fabricated or not. And that was never coded by anyone."

### **3\. Seguridad Agéntica: El proyecto "Crab Trap"**

Para desplegar estos agentes de forma segura en flujos de trabajo críticos, Franceschi explica que la única forma de escalar el monitoreo de una IA es usando otra IA. Por ello, construyeron una capa tecnológica de código abierto.

"...we actually built this entire technology layer. We actually call it crab trap funnily enough. Where the idea is when you have something like opencloud running the best way to monitor what an agent is doing isn't to have a human looking at it. Is to actually have another LLM looking at it."

"So we build this thing that effectively intercepts all the traffic coming out of an open claw instance and routes it through another LLM. That's through an HTTP proxy that screens all the traffic and says, is this something that a recruiter agent should be doing?"

"And it can go in and block that request at the network layer while the agent itself is not even aware that's happening."

### **4\. Automatización del flujo de trabajo del CEO ("Lemon Pie")**

Franceschi confiesa que automatizó gran parte de su vida y sus labores como CEO usando un sistema basado en OpenClaw, al cual bautizó como "Lemon Pie".

"I use it personally to do everything at this point. I literally run brex through opencloud right now."

"So I build this autopilot system that starts with this signal ingestion pipeline. And basically, the way it works is it screens my email, my slack, Google Docs, WhatsApp, a few different data sources."

"I decided to build my automation in my life around two concepts, people and programs... it denormalizes signals and then it processes them. And then it produces this very clean summary of everything that's happening in the company that I should care about and all the action items."

Sobre cómo el agente ejecuta tareas automáticamente usando el contexto de sus reuniones:

"And the cool thing is, because I have the signal ingestion, I can go in, and I have this other thing called an auto resolver that it can go into the list of to 2 that I have and say, how do I automatically action this task based on the context from the meeting?"

"...I can have granola listening to the conversation. Granola is running on every meeting that I have ingesting that into the signal ingestion pipeline, creating an action item."

Sobre la creación de habilidades personalizadas para el agente:

"...there's a skill that I created called review a doc as Pedro. So there are things when I'm reviewing a document or a product review or presentation that I always ask... You basically make that into a skill and then you build that into the pipeline."

### **5\. Pagos agénticos y acciones en el mundo real**

Franceschi relata cómo sus agentes pueden gastar dinero y realizar transacciones de forma autónoma integrándose con los sistemas de tarjetas virtuales de su propia empresa, Brex.

"it actually has something that we're shipping at Brax very soon. It has access to a way of creating virtual cards on Brex through an MCB."

Cuenta una anécdota de cómo la IA le compró entradas para el cine:

"We had a couple friends that were going to the movies... I literally, just forwarded the message to my open claw, and I said, buy the tickets nearby. And then it went online. Went to the Cinemark website, found the movie room, found the time, found where they were seated, and said, well, these two seats are taken. You should take the ones next. And then I was like, sure. And then it went online, put the car details, made the payment and it was done."

### **6\. Supervisión humana y responsabilidad (Accountability)**

A pesar de toda esta autonomía, Pedro recalca que los agentes de IA necesitan gerentes humanos y que la responsabilidad final sigue recayendo en las personas.

"What if Jim makes a very big mistake on hiring? Do you hold Jim accountable or do you hold an employee accountable? And actually, you need the same oversight mechanisms that you have of employees. So Jim has a manager. There's someone on the recruit team. That's actually Jim's manager."

"And give access tools inside a budget and have ways of giving feedback and make sure the feedback's incorporated. And fire gym and change gym in case things go wrong."

