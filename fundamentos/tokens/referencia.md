# Tokens · Referencia

## Medir tokens con `tiktoken` (tokenizadores de OpenAI)
```bash
pip install tiktoken
```
```python
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")   # uno de los vocabularios de OpenAI
texto = "La inteligencia artificial generativa"
ids = enc.encode(texto)

print(len(ids))                       # cantidad de tokens
print(ids)                            # los IDs
print([enc.decode([i]) for i in ids]) # cada token como texto
```
Qué mirar: la lista de pedazos te muestra **dónde cortó** el tokenizador.

## Comparar idiomas (medilo vos)
```python
for t in ["The artificial intelligence is changing design.",
          "La inteligencia artificial está cambiando el diseño."]:
    print(len(t.split()), "palabras →", len(enc.encode(t)), "tokens")
```

## Con otro proveedor
`tiktoken` mide solo los vocabularios de OpenAI. Para otros modelos usá el **contador oficial de ese proveedor** (la mayoría tiene un endpoint o una herramienta de conteo en su documentación). El resultado puede diferir bastante.

## Qué mirar de un tokenizador
| Aspecto | Por qué importa |
|---|---|
| Tamaño del vocabulario | más grande = textos más cortos en tokens, pero modelo más pesado |
| Tokens especiales | definen cómo se marcan roles y fin de texto |
| Nivel de byte | algunos trabajan con bytes y cubren cualquier carácter sin tokens "desconocidos" |
