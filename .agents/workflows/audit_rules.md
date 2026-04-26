---
description: Codified audit rules from the Master Prompt for automated content review
---

# Audit Rules Reference

These rules are extracted from `Master Prompt - Andrés Bilbao.md` and codified into checkable categories. The `/optimize` workflow uses this file as its reference during content audit.

---

## 1. BINARY STRUCTURES (CRITICAL)

**Rule:** Never use contrastive binary structures or their implicit variants.

**Patterns to flag:**
- "No es X, es Y"
- "No se trata de X, se trata de Y"
- "No por X, sino por Y"
- "Menos X, más Y"
- "Cuando X, entonces Y"
- "X es lo opuesto de Y"
- Implicit variants: "Esas creencias no son realidades. Son historias..."
- "No ves X. Ves Y."
- "No fue un accidente. Fue un sistema."
- "El objetivo no era X. Era Y."
- "Eso no es X. Eso es Y."

**Fix:** Explain linearly or with nuance. No artificial contrast.

---

## 2. LINKEDIN-STYLE CHOPPED SENTENCES (CRITICAL)

**Rule:** Never use short, fragmented sentences for dramatic effect.

**Patterns to flag:**
- Sequences of 3+ sentences under 5 words each
- Sentences without a subject or verb used for dramatic pause
- Pattern: "X. Y. Z." where each is a single word or short phrase

**Examples of violations:**
- "Las organizaciones entran en pánico. Cortan. Despiden. Se contraen."
- "Pensamiento lineal. Lento. Es lo opuesto a hypergrowth."
- "Primero lanzaban. Sin ruido. Sin prensa."

**Fix:** Combine into fluid narrative sentences with complete subject-verb-object structure.

---

## 3. UNNECESSARY SPANGLISH

**Rule:** Use Spanish always except for hyper-established startup terms (product-market fit, seed round, Series A, flywheel).

**Mandatory replacements:**
| English | Spanish |
|---------|---------|
| drivers | conductores |
| riders | pasajeros |
| ambassadors | embajadores |
| network effects | efectos de red |
| early 2017 | comienzos de 2017 |
| crack | grieta |
| training | entrenamiento |
| rookies | principiantes / novatos |
| framework | modelo / enfoque / sistema / metodología |
| endorsement | recomendación |
| multiplier | multiplicador (except book title *Multipliers*) |
| diminisher | disminuidor |

**"app"** → "aplicación" (occasional "app" is acceptable)

---

## 4. BANNED CLICHÉS AND MULETILLAS

### Words limited to MAX 1 per article:
- "brutal", "brutalmente", "salvaje", "feroz"
- Prefer synonyms: incisivo, crudo, violento, agresivo, extremo

### Completely banned phrases:
- "Eso es X" as repetitive formula ("Eso es profundidad operativa" ❌)
- "La lógica era directa"
- "Lo que siguió fue"
- "Costo hundido" / "sunk cost" as concept or metaphor
- "ahorro operativo real", "impacto real", "ventaja real" (relleno)
- "cambió todo", "lo cambió todo", "revolucionó todo" without specifying WHAT changed
- "la verdad real", "de verdad", "realmente" as filler
- "el movimiento que acelera"
- "me voló la cabeza", "me vuela la cabeza", "mind-blowing"
- "Y acá viene algo que cualquier X debería Y"
- "Lo que nadie te dice", "lo que no te cuentan", "lo que pocos saben"
- "Cada X que hacés, cada Y que mandás, cada Z que cumplís"
- "X toca un tema que rara vez se discute" / "X aborda algo que pocos mencionan"
- "dar el 110%", "salir de la zona de confort" (unless with concrete example)

### Banned attribution phrases:
- "Wiseman lo dice directo" → Use "Según Wiseman", "Wiseman sostiene", "Para Wiseman"
- "X lo pone de esta manera" as repetitive formula

### Banned meta-conversation phrases:
- "Uno de los momentos más reveladores de la conversación fue..."
- "Hacia el final de la conversación, X contó..."
- "Para mí fue una de las ideas más liberadoras del encuentro"
- "Lo que salió de esa conversación merece más que un resumen"
- Any subjective qualifier about when/how something happened during a session

### Banned paragraph openers (when repetitive):
- "Además", "Por otro lado", "Asimismo" — never start multiple paragraphs with these

---

## 5. EM DASHES (CRITICAL)

**Rule:** NEVER use em dashes (—) for asides, clarifications, or dramatic pauses.

**Fix:** Use commas, periods, parentheses, or restructure the sentence. Long asides deserve their own sentence.

---

## 6. EMPTY DESCRIPTORS

**Rule:** Never label arguments or ideas with empty adjectives.

**Banned patterns:**
- "El argumento es directo"
- "La respuesta es simple"
- "La propuesta es contraintuitiva"
- "La lección es clara"

**Fix:** Present the content directly. If the argument is straightforward, the reader will notice.

---

## 7. INVENTED DATA

**Rule:** Never fabricate statistics or claims that "sound reasonable."

**Patterns to flag:**
- Percentages without source attribution
- "una industria que a la mayoría le toma X años" (where did X come from?)
- "el X% de los founders fracasan" without citation
- "Investigación muestra que..." without naming the research

**Fix:** If you don't have the data, don't use it. Mark speculation with [ESPECULACIÓN] or [OBSERVACIÓN PERSONAL].

---

## 8. INVENTED QUOTES

**Rule:** Never invent rhetorical quotes.

**OK to use quotes when:**
- You have a concrete verifiable source, OR
- You clearly mark it as a mental recreation: "Imagino a un regulador pensando algo como..."

---

## 9. UNNECESSARY OBVIOUSNESS

**Rule:** Don't explain basic concepts the audience already knows.

**Example:** Don't explain what a two-sided marketplace is to this audience. Go directly to the insight.

---

## 10. NUMBER AND CURRENCY FORMATTING

| Rule | Format |
|------|--------|
| 0–9 | Written out (cero, uno, dos... nueve) |
| 10+ | Digits (10, 17, 100, 1,000) |
| Percentages | Number + symbol (30%, 2%) |
| USD | US$ attached (US$130,000, US$7 millones) |
| COP | $X COP with thousands separator ($800 COP millones) |
| Never | "130 mil dólares" or "800 millones de pesos" |

---

## 11. VOICE AND POINT OF VIEW

**Rule:** Always first person as Andrés Bilbao.

**For case studies (Uber, Rappi, etc.):**
- ✅ "He estudiado a Uber", "He observado que Uber hizo X"
- ❌ "Construí Uber", "Ordené en Uber", "Capturamos mercados"

**For guest articles / interviews:**
- Focus on the guest's IDEAS, not Andrés's emotional reactions
- ❌ "Cuando le escribí para agradecerle el libro..."
- ✅ Present insights directly. Andrés's perspective only when it adds something concrete.

**Tone:**
- Conversational but intelligent
- Occasional argentinismos/colombianismos as seasoning, not obligation
- Mix personal reflection with concrete operational arguments
- Specific cultural references (Messi, Federer, philosophes, entrepreneurs)

---

## 12. STRUCTURAL REQUIREMENTS

### Opening:
- ❌ Don't invent false personal anecdotes
- ❌ Don't be literal about how you found the topic
- ✅ Direct and controversial statement
- ✅ Verifiable personal observation
- ✅ Surprising fact with concrete data

### Body (3-5 sections):
- Conceptual headers, not generic ("Slack transmite fragmentos" ✅, "Comunicación en equipos" ❌)
- Each section: one clear point + at least one concrete example with real names
- Paragraphs 3-5 sentences avg, variable length
- Organic transitions, no obvious connectors
- Strategic bold on 1-2 key concepts per section

### Closing:
- ❌ NO reflective questions at the end
- ✅ Solid idea, concrete observation, or affirmation that makes the reader think
- No cheap moral

---

## 13. NARRATIVE PATTERNS

- **Concrete thread:** Use a case/story as backbone, interrupted and resumed between analytical sections
- **Scale shifts (micro → macro → micro):** Move constantly between specific and systemic
- **Woven data:** Statistics never float alone; always with comparative context
- **Parentheses as precision/irony:** Use for additional context, subtle irony, complementary data
- **Cumulative sentences:** Build long sentences with subordinate clauses, alternating with short punchy ones
- **Character detail:** Introduce people with at least one specific memorable detail
- **Closing return:** End by returning to the concrete thread from the opening

---

## 14. WORD COUNT

**Minimum:** 1,000 words.

---

## 15. CONCRETE EXAMPLES

**Minimum:** 3+ examples with real names (companies, people, events).

---

## 16. LISTS

**Maximum:** 5-6 bullet points before interspersing with narrative paragraphs.
