# Tokens · Conceptos

## 1. El problema: ¿con qué unidades lee un modelo?

Un modelo trabaja con números, no con letras. Hay que decidir **en qué pedazos cortar el texto** antes de convertirlo en números. Tres opciones:

| Unidad | Ejemplo con "inteligencia" | Problema |
|---|---|---|
| **Letras** | i-n-t-e-l-i-g-e-n-c-i-a (12 piezas) | secuencias larguísimas, cada pieza dice poco |
| **Palabras enteras** | inteligencia (1 pieza) | vocabulario gigante; no sabe qué hacer con palabras nuevas, errores de tipeo o conjugaciones raras |
| **Pedazos de palabra** | intel + igencia (2 piezas) | equilibrio: vocabulario manejable y cubre cualquier palabra |

Los modelos usan la tercera: **tokens de subpalabra**. Un **token** es cada uno de esos pedazos. Puede ser una palabra común entera, un trozo de palabra, un signo de puntuación o incluso un espacio.

## 2. Cómo se arma el vocabulario: BPE paso a paso

El método más usado se llama **BPE** (*Byte Pair Encoding*). La idea: empezar con letras sueltas y **fusionar repetidamente el par de símbolos que más aparece juntos**.

Ejemplo con un corpus minúsculo: `bajo bajar bajada alto altura`

```text
Inicio (cada letra es un símbolo):  b a j o | b a j a r | b a j a d a | a l t o | a l t u r a

Paso 1: el par que más se repite es  b+a  → se crea el símbolo "ba"
Paso 2: ahora "ba"+"j" es el más frecuente → "baj"
Paso 3: "a"+"l" → "al"
Paso 4: "al"+"t" → "alt"
...
```
Cada fusión agrega **un símbolo nuevo al vocabulario**. Se repite hasta llegar al tamaño deseado (en modelos reales, decenas o cientos de miles de tokens). El resultado es una **lista ordenada de reglas de fusión**.

Para tokenizar un texto nuevo, se parte de letras sueltas y se **aplican las fusiones en el mismo orden**. Resultado: las palabras comunes quedan en pocos tokens, y las raras se descomponen en pedazos conocidos.

Podés ver esto funcionando:
```bash
python3 ejemplos/bpe_juguete.py
```
```text
bajo     -> ['bajo_']
bajada   -> ['bajad', 'a_']
altura   -> ['alt', 'u', 'r', 'a_']
bajaste  -> ['baja', 's', 't', 'e', '_']     ← no estaba en el corpus, se arma con pedazos
xyz      -> ['x', 'y', 'z', '_']             ← no se parece a nada: letras sueltas
```
(Acá `_` marca el fin de palabra.) Lo central: **lo frecuente se comprime en pocos tokens; lo raro se parte en muchos**.

## 3. Del texto a los números

Cada token del vocabulario tiene un **ID** numérico. El proceso:
```text
"Hola mundo"  →  tokens: ["Hola", " mundo"]  →  IDs: [9906, 1917]
```
(los números son ilustrativos: cambian en cada modelo). El modelo **nunca ve letras**: ve esa lista de IDs. Y la respuesta que genera también es una lista de IDs que después se traduce de vuelta a texto.

Detalles que sorprenden:
- **El espacio suele formar parte del token:** `" mundo"` (con espacio) y `"mundo"` (sin espacio) son tokens distintos.
- **Mayúsculas y minúsculas** son tokens distintos: `"Hola"` ≠ `"hola"`.
- Los **tokens especiales** marcan estructura: inicio/fin de texto, roles de una conversación (usuario, asistente), etc.

## 4. Cada modelo tiene su propio tokenizador

El tokenizador se **entrena junto con el modelo y es parte de él**. Consecuencias:
- El mismo texto da **cantidades de tokens distintas** en modelos o proveedores distintos.
- **No se pueden comparar** números de tokens entre proveedores sin medir con cada tokenizador.
- Si usás un proveedor, usá **su** contador oficial (la mayoría ofrece uno).

## 5. Por qué importa en la práctica

### Costo
Los proveedores **cobran por token** (los de entrada y los de salida suelen tener precio distinto). Un texto que se parte en más tokens cuesta más y es más lento de procesar. Los precios cambian: consultá siempre la página de precios del proveedor.

### Límites
La **ventana de contexto** se mide en tokens (ver *Contexto*). Lo que entra en ella depende de cuántos tokens ocupa tu texto, no de cuántas palabras.

### Idioma
Los tokenizadores se entrenaron con más texto de unos idiomas que de otros. En general, **idiomas menos representados necesitan más tokens por la misma cantidad de palabras**. Un texto en español suele usar más tokens que su equivalente en inglés en muchos tokenizadores; la diferencia exacta depende del modelo y hay que **medirla**, no suponerla.

### Código, números y símbolos
Los números largos, las URL, los identificadores y el código con símbolos raros suelen partirse en **muchos tokens pequeños**.

## 6. Las rarezas que se explican por los tokens

El modelo **no ve letras**, ve tokens. Eso explica fallas que parecen absurdas:

- **Contar letras** ("¿cuántas erres tiene *aterrizaje*?"): el modelo ve `[aterr][iza][je]` o algo parecido, no cada letra. Contar letras exige acceder a algo que no tiene a mano.
- **Invertir o deletrear palabras**: mismo motivo.
- **Aritmética con números largos**: los números se parten en trozos arbitrarios, lo que dificulta operar dígito a dígito.
- **Rimas y juegos de palabras por sonido**: el modelo no "oye" las palabras.
- **Comportamientos distintos por espacios o mayúsculas**: `"Hola"` y `" hola"` son entradas distintas.

Regla práctica: **si la tarea depende de letras individuales o de aritmética exacta, no confíes solo en el modelo**: dale una herramienta (código) o verificá el resultado.

## 7. Estimar sin medir (solo como orden de magnitud)

Para textos en inglés, una regla común es que **un token son unas 3-4 letras, o unas tres cuartas partes de una palabra**. Para español suele haber **más tokens por palabra**. Usalo solo para estimar presupuestos grosso modo; para decisiones que importan, **medí con el tokenizador del proveedor** (ver `referencia.md`).

## 8. Para seguir
Ya sabés con qué unidades trabaja el modelo. Ahora: cómo se representa el significado de cada una con números. Siguiente: *Embeddings*.

## Ver también
- [Contexto](../contexto/README.md)
- [Embeddings](../embeddings/README.md)
