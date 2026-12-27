# Tokens: conceptos

Un modelo de lenguaje no lee letras ni palabras: lee **tokens**. Este documento explica qué son, cómo se decide en qué pedazos se corta un texto, qué consecuencias tiene eso sobre el costo, los límites y las fallas del modelo, y cómo calcular cuántos tokens ocupa un texto.

## 1. El problema: ¿con qué unidades lee un modelo?

Un modelo trabaja con números. Antes de convertir un texto en números hay que decidir **en qué pedazos cortarlo**. Hay tres opciones posibles, y las tres tienen ventajas y problemas. Tomemos como ejemplo la palabra "inteligencia":

| Unidad | Cómo queda | Problema |
|---|---|---|
| **Letras** | i-n-t-e-l-i-g-e-n-c-i-a (12 piezas) | Las secuencias son larguísimas y cada pieza dice muy poco |
| **Palabras enteras** | inteligencia (1 pieza) | El vocabulario se vuelve gigante y el modelo no sabe qué hacer con palabras nuevas, errores de tipeo o conjugaciones raras |
| **Pedazos de palabra** | intel + igencia (2 piezas) | Es un equilibrio: el vocabulario es manejable y cualquier palabra se puede armar |

Los modelos usan la tercera opción, los **tokens de subpalabra**. Un **token** es cada uno de esos pedazos: puede ser una palabra común entera, un trozo de palabra, un signo de puntuación o hasta un espacio.

## 2. Cómo se arma el vocabulario: BPE

El método más usado para decidir los pedazos se llama **BPE** (*Byte Pair Encoding*). Su idea es simple: se empieza con letras sueltas y se **fusiona, una y otra vez, el par de símbolos que más aparece junto**. Cada fusión agrega un símbolo nuevo al vocabulario.

Veámoslo con un corpus minúsculo, formado por las palabras `bajo bajar bajada alto altura`. Al comienzo, cada letra es un símbolo:

```text
b a j o | b a j a r | b a j a d a | a l t o | a l t u r a
```

Entonces se repite el procedimiento:

1. El par que más se repite es `b` + `a`, así que se crea el símbolo `ba`.
2. Ahora el par más frecuente es `ba` + `j`, y se crea `baj`.
3. Después `a` + `l` forma `al`.
4. Y `al` + `t` forma `alt`.

El proceso sigue hasta llegar al tamaño de vocabulario deseado (en los modelos reales, decenas o cientos de miles de tokens). El resultado es una **lista ordenada de reglas de fusión**.

Para tokenizar un texto nuevo, se parte de letras sueltas y se aplican esas fusiones en el mismo orden. Las palabras comunes terminan en pocos tokens, y las raras se descomponen en pedazos que el vocabulario ya conoce. El ejemplo del tema lo muestra:

```bash
python3 ejemplos/bpe_juguete.py
```

```text
bajo     -> ['bajo_']
bajada   -> ['bajad', 'a_']
altura   -> ['alt', 'u', 'r', 'a_']
bajaste  -> ['baja', 's', 't', 'e', '_']     ← no estaba en el corpus: se arma con pedazos
xyz      -> ['x', 'y', 'z', '_']             ← no se parece a nada: letras sueltas
```

En esta salida, `_` marca el fin de una palabra. Lo central es la regla que se desprende: **lo frecuente se comprime en pocos tokens y lo raro se parte en muchos**.

## 3. Del texto a los números y de vuelta

Cada token del vocabulario tiene un número de identificación (un *ID*). El modelo nunca ve letras: ve una lista de IDs. Y lo que genera también es una lista de IDs, que después se traduce de vuelta a texto.

![El texto se corta en tokens, cada token pasa a un número, el modelo trabaja con números y devuelve números que se traducen a texto](diagramas/texto-a-ids.png)

Los números del diagrama son ilustrativos, porque cambian de un modelo a otro. Hay tres detalles que suelen sorprender:

- **El espacio suele formar parte del token.** `" mundo"` (con espacio) y `"mundo"` (sin espacio) son tokens distintos.
- **Las mayúsculas y las minúsculas son tokens distintos.** `"Hola"` no es lo mismo que `"hola"`.
- **Existen tokens especiales** que marcan la estructura: el inicio y el fin del texto, los roles de una conversación (usuario, asistente), etcétera.

## 4. Cada modelo tiene su propio tokenizador

El tokenizador se entrena junto con el modelo y es parte de él. Esto tiene tres consecuencias:

- El mismo texto da **cantidades de tokens distintas** en modelos o proveedores distintos.
- No se pueden comparar cantidades de tokens entre proveedores sin medir con el tokenizador de cada uno.
- Si usás un proveedor, conviene usar **su** contador oficial (la mayoría ofrece uno).

## 5. Por qué importa en la práctica

### Costo

Los proveedores cobran por token, y los de entrada y los de salida suelen tener precios distintos. Un texto que se parte en más tokens cuesta más y tarda más en procesarse. Los precios cambian seguido, así que conviene consultar siempre la página de precios del proveedor.

### Límites

La ventana de contexto se mide en tokens, no en palabras. Cuánto entra en ella depende de cuántos tokens ocupa tu texto.

### Idioma

Los tokenizadores se entrenaron con más texto de unos idiomas que de otros. En general, los idiomas menos representados necesitan más tokens para la misma cantidad de palabras. En muchos tokenizadores un texto en español usa más tokens que su equivalente en inglés, pero la diferencia exacta depende del modelo y hay que medirla en lugar de suponerla.

### Código, números y símbolos

Los números largos, las URL, los identificadores y el código con símbolos poco comunes suelen partirse en muchos tokens pequeños.

## 6. Las rarezas que se explican por los tokens

Como el modelo ve tokens y no letras, fallan de maneras que parecen absurdas:

- **Contar letras.** Si le preguntás cuántas erres tiene "aterrizaje", el modelo no ve las letras sino algo parecido a `[aterr][iza][je]`. Contarlas exige acceder a algo que no tiene a mano.
- **Invertir o deletrear palabras.** Es el mismo problema.
- **Hacer aritmética con números largos.** Los números se parten en trozos arbitrarios, y eso dificulta operar dígito a dígito.
- **Rimar o jugar con el sonido.** El modelo no "oye" las palabras, solo ve sus tokens.
- **Reaccionar distinto a espacios o mayúsculas.** `"Hola"` y `" hola"` son entradas diferentes.

De acá sale una regla práctica: si la tarea depende de letras individuales o de aritmética exacta, no confíes solo en el modelo. Dale una herramienta (por ejemplo, código) o verificá el resultado.

## 7. Estimar sin medir

Para textos en inglés, una regla común es que un token equivale a unas tres o cuatro letras, o a unas tres cuartas partes de una palabra. Para el español suele haber más tokens por palabra. Esta estimación sirve solo para calcular presupuestos de manera aproximada. Para decisiones que importan, conviene medir con el tokenizador del proveedor, como se indica en la referencia del tema.

## Para seguir

Ya sabés con qué unidades trabaja el modelo. El paso siguiente es ver cómo se representa con números el significado de cada una, en el tema *Embeddings*.

## Ver también
- [Contexto](../contexto/README.md)
- [Embeddings](../embeddings/README.md)
