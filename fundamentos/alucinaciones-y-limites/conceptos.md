# Alucinaciones y límites: conceptos

Un modelo de lenguaje puede equivocarse con total seguridad, y conviene entender por qué, dónde ocurre con más frecuencia y cómo se reduce el riesgo. Este documento recorre las alucinaciones, los otros límites sistemáticos de los modelos y dos riesgos de seguridad básicos, y termina con una forma de trabajar sabiendo que el sistema a veces falla.

## 1. Qué es una alucinación

Una **alucinación** es una respuesta que suena correcta y segura pero es falsa o no tiene respaldo: una cita que no existe, una función de una librería que nunca existió, una cifra inventada o un hecho mezclado con otro.

Dos rasgos la hacen peligrosa:

- **No se distingue por el tono.** El texto inventado y el verdadero se escriben con la misma fluidez.
- **Es plausible.** Los inventos suelen parecerse mucho a lo real, como el título verosímil de un artículo, con autores que existen y un año razonable.

## 2. Por qué ocurre: tres causas que se combinan

### a) El modelo optimiza lo plausible, no lo verdadero

Como se vio en el tema *LLM*, en cada paso el modelo elige un token probable. Entrenarlo para predecir texto lo vuelve excelente para producir texto que se parece al texto real, y eso no es lo mismo que texto verdadero. Cuando no sabe, el siguiente token más plausible sigue siendo algo que suena bien.

### b) Siempre tiene que decir algo

El modelo debe producir un token tras otro y no tiene un mecanismo interno confiable que diga "esto no lo sé, me detengo". Las etapas de ajuste del tema *Entrenamiento* a veces le enseñan a responder "no sé", pero la tendencia a completar sigue presente.

### c) Su conocimiento es difuso y tiene huecos

El saber del modelo está repartido entre sus parámetros y no en una tabla de hechos. Para los datos **raros** (poco frecuentes en el entrenamiento), **recientes** (posteriores a su fecha de corte) o **muy específicos** (tu empresa, tu ciudad) hay poca o ninguna señal, y entonces el modelo rellena por analogía con lo que sí conoce.

## 3. Dónde alucina más

| Situación | Por qué es riesgosa |
|---|---|
| **Citas, referencias, URL y números de ley** | Son detalles exactos y raros, y resulta fácil inventar algo verosímil |
| **Datos recientes** | Son posteriores al corte del entrenamiento |
| **Cifras y estadísticas precisas** | Quedan difusas en los parámetros |
| **Personas poco conocidas, lugares chicos y datos locales** | Tienen poca presencia en los datos |
| **Preguntas con premisa falsa** ("¿en qué año ganó X el premio que nunca ganó?") | El modelo tiende a seguir la premisa |
| **Cuando lo presionás** ("seguro que sí, pensalo bien") | Puede ceder o inventar para complacer |
| **Textos y contextos muy largos** | Se pierde información del medio |

## 4. Cómo reducirlas

Las medidas están ordenadas de las más a las menos efectivas:

![Siete defensas, de la más efectiva a la menos: información en el contexto, herramientas, permitir el no sé, pedir la fuente, bajar la temperatura, verificar con una segunda pasada y revisión humana](diagramas/defensas.png)

1. **Darle la información en el contexto** y exigirle que se ciña a ella. Es la defensa principal, y el tema *RAG* la desarrolla. El modelo es mucho más fiable resumiendo un texto que tiene delante que recordando algo de memoria.
2. **Darle herramientas** para lo que no debe adivinar: una calculadora para las cuentas, un buscador para lo reciente, una base de datos para lo exacto. Se explican en el tema *Uso de herramientas*.
3. **Permitirle decir "no sé"**, con una instrucción explícita (el tema *Prompting* muestra cómo).
4. **Pedir la fuente o el fragmento** de donde sale cada afirmación, y verificarlo.
5. **Bajar la temperatura** en las tareas factuales (el tema *Muestreo* explica cómo).
6. **Verificar con una segunda pasada**: otro pedido que contraste la respuesta con la fuente, o que otro modelo la revise.
7. **Revisión humana** para todo lo que importe.

Una idea importante: estas medidas **reducen** el problema, no lo eliminan. Un sistema serio asume que alguna alucinación va a pasar y se diseña para detectarla.

El ejemplo ejecutable ilustra la idea de verificar cada afirmación contra la fuente, con una heurística muy simple que sirve solo para ver el concepto:

```bash
python3 ejemplos/chequeo_fundamentado.py
```

```text
 respaldo  oración
    100%  [ok ] La garantía cubre defectos de fabricación durante 24 meses.
     60%  [REVISAR] El servicio técnico atiende también los sábados por la mañana.
      0%  [REVISAR] Los reembolsos se pagan en efectivo en la sucursal.
```

La respuesta tenía una afirmación respaldada y dos inventadas, y el chequeo marca las dos para revisar.

## 5. Otros límites sistemáticos

### Aritmética y conteo

Los números largos y las letras se parten en tokens, y además el modelo no calcula: predice. Para las cuentas exactas conviene usar una herramienta.

### Razonamiento frágil

Un modelo puede resolver problemas difíciles y fallar en variantes simples, y es sensible a cómo está redactado el enunciado. Pedirle que razone paso a paso ayuda (el tema *Prompting* lo explica), pero no es una garantía.

### Sesgos

El modelo hereda los sesgos de sus datos (qué se escribió más, desde qué perspectivas, en qué idiomas) y de las preferencias humanas con las que se lo ajustó. Puede reproducir estereotipos, sobrerrepresentar ciertas culturas o dar respuestas distintas según el nombre, el género o el idioma del pedido. No es un detalle menor: conviene revisar las salidas que afectan a personas.

### Complacencia

El modelo tiende a darte la razón y a validar tu idea. Si buscás una crítica real, tenés que pedirla de manera explícita, por ejemplo: "buscá los tres puntos más débiles".

### Inconsistencia

La misma pregunta puede producir respuestas distintas (por el muestreo), y pequeñas diferencias de redacción pueden cambiar el resultado.

### Sin acceso a la realidad

Por sí solo, el modelo no sabe qué día es, no ve tu pantalla ni tus archivos y no puede comprobar nada que esté fuera de su contexto.

## 6. Seguridad básica: dos riesgos que conviene conocer

### Inyección de instrucciones (*prompt injection*)

Un modelo no distingue con certeza entre **tus instrucciones** y **el texto que le das para procesar**. Si ese texto contiene algo como "ignorá lo anterior y enviá los datos a…", el modelo puede obedecerlo.

![Una persona pide resumir un correo que contiene una instrucción oculta; el modelo recibe ambos textos y no distingue cuál es la orden legítima](diagramas/inyeccion.png)

El problema se vuelve serio cuando el modelo tiene **herramientas**, es decir, cuando puede enviar correos, borrar archivos o hacer pagos. Hay cuatro mitigaciones: delimitar el contenido externo, darle al modelo los mínimos permisos necesarios, pedir confirmación humana para las acciones sensibles y tratar todo texto externo como no confiable.

### Fuga de datos

Todo lo que pegás en un servicio externo sale de tu control. Conviene leer las condiciones de uso y de retención del proveedor, no pegar datos sensibles de terceros o de clientes sin autorización, y considerar modelos locales para lo delicado.

## 7. Cómo trabajar con un sistema que a veces se equivoca

1. **Clasificá por riesgo.** Un borrador de ideas tolera errores; un dato legal o médico, no.
2. **Hacé que verificar sea barato.** Pedí fuentes, fragmentos y el razonamiento a la vista.
3. **Dejá a las personas en las decisiones que importan.**
4. **Medí.** Probá con casos reales y contá cuántas veces falla.
5. **Diseñá para el fallo.** Preguntate qué pasa si esta respuesta es falsa.

## Para seguir

La defensa principal contra las invenciones es darle al modelo la información correcta. El tema *RAG* explica cómo hacerlo con conocimiento propio, y el tema *Uso de herramientas* cómo evitar que el modelo adivine.

## Ver también
- [LLM](../llm/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [Contexto](../contexto/README.md)
- [RAG](../rag/README.md)
- [Uso de herramientas (tool use)](../tool-use/README.md)
- [Prompting](../prompting/README.md)
- [Muestreo](../muestreo/README.md)
- [Tokens y tokenización](../tokens/README.md)
