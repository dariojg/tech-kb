# IA general · Conceptos

> Este es el tema con **más desacuerdo entre especialistas**. Acá se presentan las definiciones y las posiciones; no hay una respuesta única aceptada. Entrenar el criterio es parte del objetivo.

## 1. Tres escalones (la clasificación más usada)

| Nivel | Nombre | Qué es | ¿Existe? |
|---|---|---|---|
| 1 | **IA estrecha** (*narrow AI, ANI*) | hace bien **una tarea o un conjunto acotado** | sí, todo lo que usás hoy |
| 2 | **IA general** (*AGI*) | iguala a un humano **en la amplitud de tareas cognitivas**, y puede aprender tareas nuevas | no hay consenso: algunos dicen "casi", otros "lejos" |
| 3 | **Superinteligencia** (*ASI*) | **supera ampliamente** a los humanos en prácticamente todo | no, es hipotética |

```text
 IA estrecha ───────────▶ IA general ─────────────▶ Superinteligencia
 (una tarea)             (cualquier tarea           (mejor que los humanos
                          cognitiva humana)          en casi todo)
        ▲ estamos acá (según casi todos)       ▲ ¿acá? es lo que se discute
```

## 2. Por qué cuesta tanto definir AGI
No existe una definición única. Distintos autores ponen el listón en cosas distintas:

- **Por capacidades:** "hacer cualquier tarea intelectual que haga un humano".
- **Por economía:** "reemplazar a un humano en la mayoría de los trabajos con valor económico".
- **Por aprendizaje:** "adquirir **eficientemente** habilidades nuevas, no solo aplicar las que ya trae" (esta es la línea de Chollet).
- **Por autonomía:** "operar de forma independiente durante períodos largos hacia objetivos".

La consecuencia: **dos personas pueden decir "ya llegamos" y "faltan décadas" sin contradecirse**, porque hablan de cosas distintas. Cada vez que escuches una predicción, preguntate: *¿qué definición de AGI está usando?*

### Un marco para ordenar la discusión: niveles y amplitud
Morris et al. (Google DeepMind) proponen medir en dos ejes:
- **Rendimiento** (de "emergente" a "sobrehumano").
- **Generalidad** (de una tarea acotada a una amplia gama).

Lo útil de ese enfoque: **AGI deja de ser un umbral binario** y pasa a ser una escala con grados, como los niveles de conducción autónoma. Así se puede decir "esta IA es muy sobrehumana en una tarea estrecha y apenas competente en muchas": que es, en buena medida, la situación actual.

## 3. Dónde estamos: lo que hoy sí y lo que hoy no

**Los sistemas actuales (LLM y agentes) muestran:**
- Amplitud inusual: escriben, programan, traducen, razonan sobre problemas muy variados con **un mismo modelo**.
- Rendimiento alto o experto en muchos exámenes y tareas definidas.
- Capacidad de usar herramientas y encadenar pasos (*Agente y harness*).

**Y todavía tienen límites claros** (varios ya vistos en *Alucinaciones y límites*):
- **Fiabilidad irregular:** brillantes en una tarea y torpes en una variante simple.
- **Alucinaciones** y falta de calibración sobre lo que saben.
- **Aprendizaje:** no aprenden de la experiencia durante el uso; su conocimiento se fija en el entrenamiento (*Entrenamiento*) y lo "nuevo" vive solo en el contexto.
- **Autonomía larga y confiable:** en tareas extensas se pierden, acumulan errores o se desvían.
- **Eficiencia al aprender:** necesitan cantidades de datos enormes comparadas con una persona.
- **Comprensión del mundo físico y causal:** menos sólida que su soltura con el lenguaje.
- **Metas propias:** no tienen deseos ni objetivos propios en sentido humano; persiguen lo que se les indica.

## 4. Cómo se intenta medir
- **Exámenes y *benchmarks*** (pruebas estandarizadas): útiles, pero se **saturan** (los modelos llegan al tope) y pueden **contaminarse** (estar en los datos de entrenamiento, *Entrenamiento*).
- **ARC** (Chollet): rompecabezas visuales que exigen **inferir una regla nueva** a partir de pocos ejemplos; pensado para medir **eficiencia de aprendizaje** y no memorización.
- **Tareas largas del mundo real:** cuánto tiempo puede trabajar solo un agente en un proyecto antes de fallar.
- **Evaluaciones de uso económico:** qué parte de los trabajos puede hacer.

**Ley de Goodhart aplicada a la IA:** *cuando una medida se vuelve un objetivo, deja de ser una buena medida.* Si se entrena para un examen, aprobarlo deja de demostrar inteligencia general.

## 5. Las grandes posiciones

| Posición | Idea | Argumento típico |
|---|---|---|
| **Escalar alcanza** | más datos, cómputo y mejoras de entrenamiento llevan a AGI | las leyes de escala han sido sorprendentemente regulares (*Entrenamiento*) |
| **Hace falta algo más** | los LLM solos no alcanzan: faltan modelos del mundo, memoria, planificación, aprendizaje continuo | los límites de la sección 3 persisten al crecer |
| **Es el concepto el que está mal** | "inteligencia general" no es una cosa única medible | la inteligencia humana tampoco es un solo número; los sistemas son distintos de nosotros |
| **"Loros estocásticos"** | los modelos recombinan patrones sin comprensión | (Bender et al.) pone el foco en daños presentes más que en AGI |
| **Escépticos de los plazos** | la AGI está lejos o es difícil que llegue | historia de predicciones fallidas en IA |

Sobre los **plazos**: las predicciones de especialistas varían enormemente, de pocos años a décadas o nunca. Esa dispersión es información: indica incertidumbre real. Desconfiá de las certezas, sean optimistas o pesimistas.

## 6. Por qué se discute con tanta fuerza: lo que está en juego

### a) Riesgos presentes, que no dependen de AGI
Muchos daños ya ocurren con IA estrecha o generativa actual: desinformación y deepfakes, sesgos, violaciones de privacidad, concentración de poder, impacto en el trabajo, uso en ciberataques, dependencia de pocos proveedores. Hay quien sostiene que hablar de AGI **distrae** de estos problemas concretos.

### b) Riesgos de sistemas más capaces
Si los sistemas llegan a ser muy capaces y autónomos, aparecen preguntas de **seguridad y alineación**:
- **El problema de la alineación:** lograr que el sistema persiga lo que **realmente queremos** y no una versión literal o deformada de lo que le pedimos. Ejemplo clásico: pedir "maximizar los clics" y obtener contenido sensacionalista.
- **Especificación de objetivos:** es muy difícil escribir completamente lo que valoramos; los sistemas explotan las lagunas (*reward hacking*).
- **Supervisión:** cómo controlar sistemas que en ciertas tareas superan al supervisor humano.
- **Concentración y mal uso:** quién controla las capacidades más potentes.
- **Rapidez de cambio:** si las capacidades avanzan más rápido que nuestra capacidad de evaluarlas y regularlas.

Amodei et al. (*Concrete Problems in AI Safety*) ordenan problemas técnicos concretos y ya observables en sistemas actuales: efectos secundarios no deseados, explotación de la recompensa, supervisión escasa, comportamiento al cambiar de situación, exploración segura.

### c) Beneficios posibles
Aceleración científica y médica, acceso ampliado a educación y conocimiento experto, productividad, automatización de tareas tediosas. Cualquier debate serio evalúa **beneficios y riesgos a la vez**.

## 7. Impacto en el trabajo y en tu práctica
Lo que se puede decir con cierta solidez, sin predecir plazos:
- La IA actual **automatiza tareas, no oficios completos**: un trabajo es un conjunto de tareas, y algunas se asisten más que otras.
- Es **desigual entre disciplinas y entre personas:** quien sabe dirigirla, evaluarla y combinarla multiplica su alcance.
- **El criterio humano gana valor:** definir qué construir, juzgar la calidad, decidir qué automatizar y qué no, y responsabilizarse del resultado.
- Hay tareas y decisiones donde **debe quedar una persona** por razones éticas, legales o de confianza.

Por eso esta base de conocimiento insiste en cómo **dirigir** (especificar, dar contexto, evaluar, iterar) y no solo en usar herramientas: es una habilidad que se mantiene útil aunque cambien los modelos.

## 8. Cómo leer noticias y afirmaciones sobre AGI
Preguntas para filtrar:
1. **¿Qué definición de AGI se usa?**
2. **¿Cómo se midió?** ¿Con qué pruebas, y pudieron estar en el entrenamiento?
3. **¿Quién lo dice y qué interés tiene?** (vender, recaudar, regular, publicar).
4. **¿Es una demostración o un resultado reproducible?**
5. **¿Qué tareas concretas cambian para alguien como yo?**
6. **¿Se confunde capacidad con fiabilidad?** Hacer algo una vez no es hacerlo siempre.
7. **¿Se habla de riesgos presentes o solo hipotéticos? ¿De beneficios o solo de riesgos?**

## 9. Lo que tenés que recordar
1. **IA estrecha hoy; AGI sin definición única; superinteligencia hipotética.**
2. **AGI es más una escala que un umbral:** amplitud y rendimiento.
3. **Los sistemas actuales son amplios pero irregulares:** potentes y poco fiables a la vez.
4. **Hay desacuerdo genuino** sobre si escalar alcanza y sobre los plazos.
5. **Los riesgos reales ya existen,** y los de largo plazo se toman en serio por parte de especialistas, junto con los beneficios.
6. **Tu ventaja está en dirigir, evaluar y decidir.**

## Ver también
- [Agente y harness](../agente-y-harness/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Entrenamiento](../entrenamiento/README.md)
