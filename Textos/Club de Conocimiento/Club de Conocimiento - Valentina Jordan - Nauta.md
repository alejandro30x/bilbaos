# Entre más grande el incendio, más me gusta
**Fecha:** 29 de mayo de 2026

---

### Perfil de Valentina Jordan

- Trayectoria profesional desde los 23 años
  - Segundo trabajo en Grability con Andrés, Sebastián y Simón
  - 6.5 años en Rappi en diferentes roles
  - Experiencia breve en Amazon (aprendió importancia de medición)
  - Año en venture capital en Puerto Rico
  - 6 meses de desarrollo personal antes de fundar Nauta
- Actualmente en San Francisco desde principios de 2026
  - Ventaja competitiva por arbitraje de información en AI
  - Casada con Juan Pablo Ortega (CEO de Yuno, empresa de payments)

---

### Nauta: Plataforma AI para Supply Chain

- Definición del producto: "Copiloto para agentes del supply chain"
- Problema que resuelve:
  - Sistemas fragmentados (ERP, TMS, WMS) que no se comunican
  - Agentes no pueden agregar valor sin integración de datos
- Solución: Capa de datos inteligente que permite operación efectiva de agentes AI
- Métricas de crecimiento (18 meses operando, lanzado enero 7, 2025):
  - 55+ clientes en 7 países
  - 423,000 flujos automatizados end-to-end en lo que va de 2025
  - ROI promedio de clientes: 83x
  - ACV promedio: US$70,000
  - 38 empleados (28 técnicos)

---

### Estructura Organizacional y Metodología de Trabajo

- Eliminación del equipo tradicional de producto
  - Razón: Procesos demasiado estructurados y lentos para AI
  - Enfoque en velocidad e iteración rápida
- Sistema de "pods" y "misiones":
  - Misiones duran 15 días máximo
  - Cualquiera puede proponer misiones con impacto de negocio claro
  - Pods incluyen front-end, back-end y data
  - 3 días para proponer solución, 15 días para entregar
  - Responsabilidad del pod medir outcomes

---

### Implementación de Agentes AI Internos

- 38 humanos + 13 agentes como "empleados"
- Agentes con nombres humanos y roles específicos:
  - **Bernardo:** Experto en calidad de datos
  - **Robert:** Especialista en procesamiento de queues
  - **Sara:** Customer service (Teams, email, WhatsApp)
  - **Clara:** Engagement agent (conectado a Mixpanel, Hotjar)
  - **Luquitas:** DevOps
  - **Hodor:** Extrae y contextualiza información de clientes con harness específico de supply chain
- Estructura de ownership:
  - Cada agente tiene un "dueño" humano responsable de sus métricas y mejora
  - Agentes de negocio reportan a áreas de negocio (no a tech ops)
  - Chief of staff de agentes para coordinación entre ellos
- Agentes hacen retrospectivas de su propio trabajo
- Desafíos técnicos:
  - Actualizaciones de modelos requieren reentrenamiento (se "vuelven tontos")
  - Memoria a largo plazo sigue siendo problemática — en proceso de rediseño
  - Usando OpenAI con archivos centralizados por si cambia el modelo

---

### Company Brain y Arquitectura de Datos

- Sistema centralizado conectando todas las fuentes:
  - HubSpot, Databricks, Redash, GitHub, Slack, WhatsApp
  - Memoria episódica (BigQuery) y largo plazo (Notion)
- Agente documentador automático post-misiones alimenta la base de conocimiento
- Inspirado en repos públicos de Gary Tan
- Los agentes suelen tener más contexto que los humanos (acceso a código, GitHub, conversaciones)
- Desafío de seguridad: datos sensibles de clientes (precios, proveedores) se tokenizan antes de enviar a modelos. SOC 2 completo. Datos internos: velocidad primero.

---

### Diferencias Culturales: Latam vs Silicon Valley

- Ventajas de Silicon Valley:
  - Mentalidad de automatización vs trabajo manual ("el gringo automatiza todo lo que puede")
  - Extrema curiosidad y experimentación constante — prueba sin esperar validación externa
  - Presupuestos dedicados para AI sin exigir ROI inmediato
- Latam:
  - Aversión al riesgo y adopción tardía — burocracia que paraliza implementación
  - Preferencia por capital humano barato vs automatización
  - Clientes colombianos firmaron en julio 2024 y a fin de año todavía no habían implementado
- Matiz importante: "hay mucho bluff en San Francisco también — AI por AI sin propósito real"
- Valentina dejó de vender activamente en Latam por barreras de adopción
- Estrategia de talento: contratar en Latam, no en SF
  - "Los mejores ingenieros de SF están en Anthropic"

---

### Nauta House y Próximos Pasos

- Plan de casa colaborativa en San Francisco
  - ~US$10,000/mes, 10 cuartos
  - Rotación de ingenieros latinoamericanos 1-2 meses
  - Colaboración potencial con Yuno (Juan Pablo Ortega)
- Hackathons regionales cada 6 semanas
  - 7 días desde casa, resolviendo problemas corporativos reales
  - Objetivo: crear arbitraje de talento en Latam sin barrera de traslado
- Próximo hire crítico: VP de Ventas
  - Valentina aún maneja ventas directamente
  - Necesario para escalar mensaje repetible hacia buyers de 50-60 años en rural US
