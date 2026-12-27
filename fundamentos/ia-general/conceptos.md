# IA general: conceptos

La "inteligencia artificial general" (AGI) es el tema donde más discrepan los especialistas, y por eso este documento no ofrece una respuesta única. Presenta las definiciones y las posiciones principales, explica qué hace difícil definir el término, qué pueden y qué no pueden hacer los sistemas actuales y cómo leer con criterio las afirmaciones sobre el tema. Entrenar ese criterio es parte del objetivo.

## 1. Tres escalones

La clasificación más usada distingue tres niveles:

![Tres escalones: la IA estrecha, que existe hoy; la IA general, sin consenso; y la superinteligencia, hipotética](diagramas/escalones.png)

- La **IA estrecha** (*narrow AI*, ANI) hace bien una tarea o un conjunto acotado de tareas. Es todo lo que existe hoy, incluidos los modelos de lenguaje más capaces.
- La **IA general** (AGI, por *Artificial General Intelligence*) iguala a una persona en la amplitud de tareas cognitivas, y puede aprender tareas nuevas. No hay consenso sobre su cercanía: algunos dicen que falta poco y otros que falta mucho.
- La **superinteligencia** (ASI) supera ampliamente a las personas en prácticamente todo. Es una hipótesis, no algo que exista.

Según casi todos los especialistas, hoy estamos en el primer escalón. Lo que se discute es cuán cerca está el segundo.

## 2. Por qué cuesta tanto definir AGI

No existe una definición única. Distintos autores ponen el listón en cosas distintas:

- **Por capacidades:** hacer cualquier tarea intelectual que haga una persona.
- **Por economía:** reemplazar a una persona en la mayoría de los trabajos con valor económico.
- **Por aprendizaje:** adquirir de manera *eficiente* habilidades nuevas, y no solo aplicar las que ya trae. Esta es la línea de Chollet.
- **Por autonomía:** operar de forma independiente durante períodos largos hacia objetivos.

La consecuencia es que dos personas pueden decir "ya llegamos" y "faltan décadas" sin contradecirse, porque hablan de cosas distintas. Cada vez que escuches una predicción, conviene preguntarse qué definición de AGI está usando.

### Un marco para ordenar la discusión

Morris et al. (Google DeepMind) proponen medir en dos ejes: el **rendimiento**, que va de "emergente" a "sobrehumano", y la **generalidad**, que va de una tarea acotada a una amplia gama de tareas.

Lo útil de este enfoque es que **AGI deja de ser un umbral binario** y pasa a ser una escala con grados, como los niveles de conducción autónoma. Así se puede decir que una IA es muy sobrehumana en una tarea estrecha y apenas competente en muchas otras, que es en buena medida la situación actual.

## 3. Dónde estamos

**Los sistemas actuales (los modelos de lenguaje y los agentes) muestran:**

- Una amplitud inusual: escriben, programan, traducen y razonan sobre problemas muy variados con un mismo modelo.
- Un rendimiento alto, a veces de nivel experto, en muchos exámenes y tareas definidas.
- La capacidad de usar herramientas y encadenar pasos (el tema *Agente y harness* lo explica).

**Y todavía tienen límites claros**, varios de los cuales se vieron en el tema *Alucinaciones y límites*:

- **Fiabilidad irregular.** Pueden ser brillantes en una tarea y torpes en una variante simple.
- **Alucinaciones** y falta de calibración sobre lo que saben.
- **Aprendizaje.** No aprenden de la experiencia mientras se los usa: su conocimiento se fija en el entrenamiento y lo nuevo vive solo en el contexto.
- **Autonomía larga y confiable.** En tareas extensas se pierden, acumulan errores o se desvían.
- **Eficiencia al aprender.** Necesitan cantidades enormes de datos comparadas con las que necesita una persona.
- **Comprensión del mundo físico y causal.** Es menos sólida que su soltura con el lenguaje.
- **Metas propias.** No tienen deseos ni objetivos propios en el sentido humano: persiguen lo que se les indica.

## 4. Cómo se intenta medir

- **Los exámenes y los *benchmarks*** (pruebas estandarizadas) son útiles, pero se **saturan** (los modelos llegan al tope) y pueden **contaminarse**, es decir, haber estado en los datos de entrenamiento (el tema *Entrenamiento* lo explica).
- **ARC** (Chollet) es un conjunto de rompecabezas visuales que exigen inferir una regla nueva a partir de pocos ejemplos. Está pensado para medir la eficiencia de aprendizaje y no la memorización.
- **Las tareas largas del mundo real** miden cuánto tiempo puede trabajar solo un agente en un proyecto antes de fallar.
- **Las evaluaciones de uso económico** miden qué parte de los trabajos puede hacer un sistema.

Hay un principio que conviene tener presente, la **ley de Goodhart** aplicada a la IA: cuando una medida se vuelve un objetivo, deja de ser una buena medida. Si se entrena a un modelo para un examen, aprobarlo deja de demostrar inteligencia general.

## 5. Las grandes posiciones

| Posición | Idea | Argumento típico |
|---|---|---|
| **Escalar alcanza** | Más datos, más cómputo y mejoras de entrenamiento llevan a AGI | Las leyes de escala han sido sorprendentemente regulares |
| **Hace falta algo más** | Los modelos de lenguaje solos no alcanzan: faltan modelos del mundo, memoria, planificación y aprendizaje continuo | Los límites de la sección 3 persisten al crecer los modelos |
| **El concepto está mal planteado** | La "inteligencia general" no es una cosa única y medible | La inteligencia humana tampoco es un solo número, y estos sistemas son distintos de nosotros |
| **Los "loros estocásticos"** | Los modelos recombinan patrones sin comprensión | (Bender et al.) Pone el foco en los daños presentes más que en la AGI |
| **Escepticismo sobre los plazos** | La AGI está lejos o es difícil que llegue | La historia de predicciones fallidas en IA |

Sobre los **plazos**, las predicciones de los especialistas varían muchísimo, de pocos años a décadas o nunca. Esa dispersión es información: indica una incertidumbre real. Conviene desconfiar de las certezas, sean optimistas o pesimistas.

## 6. Por qué se discute con tanta fuerza

### Los riesgos presentes, que no dependen de la AGI

Muchos daños ya ocurren con la IA estrecha y generativa de hoy: desinformación y *deepfakes*, sesgos, violaciones de la privacidad, concentración de poder, impacto en el trabajo, uso en ciberataques y dependencia de pocos proveedores. Hay quienes sostienen que hablar de AGI **distrae** de estos problemas concretos.

### Los riesgos de sistemas más capaces

Si los sistemas llegaran a ser muy capaces y autónomos, aparecerían preguntas de **seguridad y alineación**:

- **El problema de la alineación** consiste en lograr que el sistema persiga lo que realmente queremos, y no una versión literal o deformada de lo que le pedimos. El ejemplo clásico es pedir "maximizar los clics" y obtener contenido sensacionalista.
- **La especificación de objetivos** es difícil, porque es complicado escribir por completo lo que valoramos, y los sistemas explotan las lagunas (*reward hacking*).
- **La supervisión** plantea cómo controlar sistemas que, en ciertas tareas, superan a quien los supervisa.
- **La concentración y el mal uso** plantean quién controla las capacidades más potentes.
- **La rapidez del cambio** preocupa si las capacidades avanzan más rápido que nuestra capacidad de evaluarlas y regularlas.

Amodei et al., en *Concrete Problems in AI Safety*, ordenan problemas técnicos concretos que ya se pueden observar en sistemas actuales: los efectos secundarios no deseados, la explotación de la recompensa, la supervisión escasa, el comportamiento ante situaciones nuevas y la exploración segura.

### Los beneficios posibles

Entre ellos están la aceleración científica y médica, el acceso ampliado a la educación y al conocimiento experto, la productividad y la automatización de tareas tediosas. Cualquier debate serio evalúa beneficios y riesgos a la vez.

## 7. Impacto en el trabajo y en tu práctica

Hay algunas afirmaciones que se pueden hacer con cierta solidez, sin necesidad de predecir plazos:

- La IA actual **automatiza tareas, no oficios completos**. Un trabajo es un conjunto de tareas, y algunas se asisten más que otras.
- El impacto es **desigual entre disciplinas y entre personas**. Quien sabe dirigirla, evaluarla y combinarla multiplica su alcance.
- **El criterio humano gana valor**: definir qué construir, juzgar la calidad, decidir qué automatizar y qué no, y responsabilizarse del resultado.
- Hay tareas y decisiones en las que **debe quedar una persona**, por razones éticas, legales o de confianza.

Por eso esta base de conocimiento insiste en cómo **dirigir** (especificar, dar contexto, evaluar, iterar) y no solo en usar herramientas. Es una habilidad que sigue siendo útil aunque cambien los modelos.

## 8. Cómo leer las noticias y afirmaciones sobre AGI

Siete preguntas ayudan a filtrar lo que leas:

1. ¿Qué definición de AGI se está usando?
2. ¿Cómo se midió? ¿Con qué pruebas, y pudieron estar en el entrenamiento?
3. ¿Quién lo dice y qué interés tiene (vender, recaudar, regular, publicar)?
4. ¿Es una demostración puntual o un resultado reproducible?
5. ¿Qué tareas concretas cambian para alguien como yo?
6. ¿Se confunde capacidad con fiabilidad? Hacer algo una vez no es hacerlo siempre.
7. ¿Se habla de riesgos presentes o solo hipotéticos? ¿De beneficios o solo de riesgos?

## 9. Qué conviene recordar

1. Hoy hay IA estrecha, la AGI no tiene una definición única y la superinteligencia es hipotética.
2. AGI es más una escala que un umbral: importan la amplitud y el rendimiento.
3. Los sistemas actuales son amplios pero irregulares: potentes y poco fiables a la vez.
4. Hay un desacuerdo genuino sobre si escalar alcanza y sobre los plazos.
5. Los riesgos reales ya existen, y los de largo plazo los toman en serio varios especialistas, junto con los beneficios.
6. Tu ventaja está en dirigir, evaluar y decidir.

## Ver también
- [Agente y harness](../agente-y-harness/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Entrenamiento](../entrenamiento/README.md)
